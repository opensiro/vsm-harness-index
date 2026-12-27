#!/usr/bin/env python3
"""Prepare one frozen Index task or a separate, read-only identity review."""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

from assessment_paths import flat_path, is_sharded, paths as assessment_paths, sharded_path
from check_discovery_queues import (
    GitHubAPI, GitHubAPIError, candidate_details, normalize_repo, recorded_ids, source_candidate_batches,
)

DEFAULT_REPOSITORY = "opensiro/vsm-harness-index"
ROOT = Path(__file__).resolve().parents[1]
ACTIVE_CONTRACT = ROOT / "data" / "active-contract.psv"

BOARD_ROW = re.compile(
    r"^\|\s*(?P<row>\d+)\s*\|\s*(?P<project>[^|]+?)\s*\|\s*`(?P<ref>(?:[0-9a-f]{40}|[0-9a-f]{64}))`\s*\|\s*\*\*?NEXT\*\*?\s*\|\s*$",
    re.MULTILINE | re.IGNORECASE,
)
COMPACT_BOARD_ROW = re.compile(
    r"^\|\s*(?P<row>\d+)\s*\|\s*(?P<project>[^|]+?)\s*\|\s*\*\*?NEXT\*\*?\s*\|\s*$",
    re.MULTILINE | re.IGNORECASE,
)
# Only an actual Markdown board heading starts a superseding snapshot.
# A checkpoint merely mentioning "Manual assessment board" is not one.
BOARD_HEADING = re.compile(
    r"(?im)^ {0,3}#{1,6}[ \t]+Manual assessment board(?:[ \t]*(?:[—–:-][^\n]*)?)?[ \t]*$"
)
CANDIDATE_ROW = re.compile(
    r"^\|\s*(?P<row>\d+)\s*\|\s*(?P<project>[^|]+?)\s*\|\s*`(?P<repository>[^`|]+/[^`|]+)`\s*\|\s*`(?P<ref>(?:[0-9a-f]{40}|[0-9a-f]{64}))`\s*\|",
    re.MULTILINE,
)


class PreflightError(RuntimeError):
    pass


@dataclass(frozen=True)
class Repository:
    id: int
    name: str
    created_at: str
    fork: bool


@dataclass(frozen=True)
class Record:
    path: Path
    repository: str
    project: str
    review_ref: str


class ReviewRequired(PreflightError):
    """A valid candidate whose assessment identity needs a separate decision."""

    def __init__(self, reason: str, records: list[Record], live: Repository | None = None):
        super().__init__(reason)
        self.related = sorted(record.path.stem for record in records)
        self.live = live


@dataclass(frozen=True)
class IdentityReview:
    issue_number: int
    row: int
    project: str
    repository: str
    review_ref: str
    reason: str
    related_records: list[str]
    github_repository_id: int | None
    current_repository: str | None
    recorded_repository_ids: tuple[int, ...] = ()
    task_type: str = "identity-review"


@dataclass(frozen=True)
class TaskEnvelope:
    issue_number: int
    issue_title: str
    task_type: str
    row: int
    project: str
    repository: str
    review_ref: str
    assessment_path: str
    assessment_path_state: str
    profile_version: str
    methodology_version: str


def read_active_contract(path: Path = ACTIVE_CONTRACT) -> tuple[str, str]:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter="|"))
    if len(rows) != 1:
        raise PreflightError(f"{path} must contain exactly one contract row")
    row = rows[0]
    profile = (row.get("profile_version") or "").strip()
    methodology = (row.get("methodology_version") or "").strip()
    if not profile or not methodology:
        raise PreflightError(f"{path} is missing profile_version or methodology_version")
    return profile, methodology


def slugify_project(project: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", project.lower()).strip("-")
    if not slug:
        raise PreflightError(f"cannot derive assessment id from project label {project!r}")
    return slug


def _record(path: Path) -> Record:
    """Read identity hints only from the header, never from examples in the body."""
    fields = {}
    with path.open(encoding="utf-8") as handle:
        first = handle.readline()
        if first.strip() == "---":
            for line in handle:
                if line.strip() == "---":
                    break
                key, sep, value = line.partition(":")
                if sep and key in ("repository", "project_name", "review_ref"):
                    if key in fields:
                        raise PreflightError(f"{path}: duplicate {key} declaration")
                    fields[key] = value.strip().strip('"').strip("'")
            else:
                raise PreflightError(f"{path}: unterminated assessment header")
        elif first.startswith("repository:"):
            # Retain the preflight reader's leading repository declaration form.
            fields["repository"] = first.split(":", 1)[1].strip().strip('"').strip("'")
    if not fields.get("repository"):
        raise PreflightError(f"{path}: missing repository declaration")
    repo = normalize_repo(fields["repository"].casefold().removeprefix("http://github.com/"))
    return Record(path, repo, fields.get("project_name", ""), fields.get("review_ref", ""))


def _valid_date(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").isoformat() + "Z" == value
    except ValueError:
        return False


def _lookup(api: GitHubAPI, repo: str, related: list[Record],
            candidate: Repository | None = None) -> Repository:
    if any(part in (".", "..") for part in repo.split("/")):
        raise PreflightError("invalid GitHub repository")
    try:
        data = api.get(f"/repos/{repo}")
    except GitHubAPIError as exc:
        if exc.status_code in (404, 410, 451):
            raise ReviewRequired(f"Repository unavailable (HTTP {exc.status_code}): {repo}",
                                 related, candidate) from exc
        raise PreflightError(f"GitHub identity lookup failed for {repo}: {exc}") from exc
    if not isinstance(data, dict) or data.get("private") is not False:
        raise ReviewRequired(f"Public identity unconfirmed for {repo}", related, candidate)
    number, name, created = data.get("id"), data.get("full_name"), data.get("created_at")
    if (type(number) is not int or number <= 0 or not isinstance(name, str)
            or not _valid_date(created) or type(data.get("fork")) is not bool):
        raise ReviewRequired(f"Incomplete repository identity for {repo}", related, candidate)
    try:
        full_name = normalize_repo(name.casefold())
    except ValueError as exc:
        raise ReviewRequired(f"Invalid repository name returned for {repo}", related, candidate) from exc
    return Repository(number, full_name, created, data["fork"])


def _catalog_dates(catalog: Path) -> dict[str, list[str]]:
    dates: dict[str, list[str]] = {}
    with catalog.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="|")
        if not {"repository", "repository_created_at"}.issubset(reader.fieldnames or []):
            raise PreflightError("Missing repository identity columns in the catalog")
        for row in reader:
            name = normalize_repo((row["repository"] or "").casefold())
            created = row["repository_created_at"]
            if not _valid_date(created):
                raise PreflightError(f"Invalid catalog entry for {name}")
            dates.setdefault(name, []).append(created)
    return dates


def _live_matches(
    api: GitHubAPI, catalog: Path, records: list[Record], repo: str, project: str, review_ref: str,
) -> tuple[Repository, list[Record]]:
    """Shortlist aliases locally. Only matching GitHub repository IDs link different names."""
    dates = _catalog_dates(catalog)
    direct = [r for r in records if r.repository == repo]
    live = _lookup(api, repo, direct)
    if live.name != repo and _lookup(api, live.name, direct, live) != live:
        raise ReviewRequired("GitHub redirect changed during lookup", direct, live)
    matches = []
    for record in records:
        old = record.repository
        # Proposed records can lack a catalog date. A title or a commit alone cannot
        # link a fork to its parent, even when both contain the exact same commit.
        known = dates.get(old, [])
        possible_alias = live.created_at in known if known else (
            (review_ref and record.review_ref == review_ref)
            or record.project.casefold() == project.casefold()
        )
        if old not in (repo, live.name) and not possible_alias:
            continue
        if len(known) > 1:
            raise ReviewRequired("Multiple catalog rows for one address",
                                 [r for r in records if r.repository == old], live)
        identity = live if old in (repo, live.name) else _lookup(api, old, [record], live)
        if known and identity.created_at not in known:
            raise ReviewRequired("Stored address may have been reassigned", [record], live)
        if identity.id != live.id:
            if identity.name == live.name:
                raise ReviewRequired("GitHub repository ID changed during lookup", [record], live)
            continue
        if identity != live:
            raise ReviewRequired("Repository history conflicts with the current identity", [record], live)
        matches.append(record)
    if len(matches) == 1 and matches[0].project.casefold() != project.casefold():
        raise ReviewRequired("Confirm which harness in this repository is in scope", matches, live)
    return live, matches


def _check_frozen_source(api: GitHubAPI, live: Repository, records: list[Record],
                         review_ref: str, expected_ids: tuple[int, ...]) -> None:
    if expected_ids and expected_ids != (live.id,):
        raise ReviewRequired("The current GitHub ID differs from the frozen intake", records, live)
    if not re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", review_ref):
        raise PreflightError("A complete frozen revision is required")
    # Bind this read to the numeric repository. A name can be reassigned.
    try:
        commit = api.get(f"/repositories/{live.id}/git/commits/{review_ref}")
    except GitHubAPIError as exc:
        if exc.status_code in (404, 409, 410, 422, 451):
            raise ReviewRequired(f"Frozen commit unavailable (HTTP {exc.status_code})",
                                 records, live) from exc
        raise PreflightError(f"GitHub commit lookup failed: {exc}") from exc
    if not isinstance(commit, dict) or commit.get("sha") != review_ref:
        raise ReviewRequired("GitHub did not confirm the full frozen commit", records, live)


def resolve_assessment_path(
    root: Path, project: str, repository: str, *, api: GitHubAPI | None = None, review_ref: str = "",
    expected_ids: tuple[int, ...] = (),
) -> tuple[str, str]:
    """The CLI supplies a live API. Offline callers get a local path check only."""
    directory = root / "assessments"
    try:
        canonical = normalize_repo(repository.casefold())
        occupied = {}
        for path in assessment_paths(directory):
            if path.stem in occupied:
                raise PreflightError(f"duplicate assessment across flat and shard: {path.stem}")
            occupied[path.stem] = _record(path)
        records = list(occupied.values())
        live = None
        if api is None:
            matches = [r for r in records if r.repository == canonical]
        else:
            live, matches = _live_matches(api, root / "data/catalog.psv", records, canonical,
                                          project, review_ref)
            _check_frozen_source(api, live, matches, review_ref, expected_ids)
    except ValueError as exc:
        raise PreflightError(f"cannot identify assessment repository: {exc}") from exc
    if len(matches) > 1:
        raise ReviewRequired(f"Possible duplicate assessments for repository {repository}", matches, live)
    if matches:
        return matches[0].path.relative_to(root).as_posix(), "existing"

    slug = slugify_project(project)
    owner = (live.name if live else canonical).split("/")[0]
    qualified = f"{slugify_project(owner)}-{slug}"
    # Two independent batches can inspect sibling forks before either file exists.
    choices = (qualified,) if live and live.fork else (slug, qualified)
    for candidate in choices:
        if candidate not in occupied:
            build_path = sharded_path if is_sharded(directory) else flat_path
            return build_path(directory, candidate).relative_to(root).as_posix(), "new"
    raise ReviewRequired(f"Assessment slug collision for {project!r} ({repository})",
                         [occupied[key] for key in choices], live)


def _request_json(url: str, token: str | None = None) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "opensiro-vsm-assessment-preflight",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return json.load(response)
    except urllib.error.HTTPError as exc:
        raise PreflightError(f"GitHub API returned HTTP {exc.code} for {url}") from exc
    except urllib.error.URLError as exc:
        raise PreflightError(f"could not reach GitHub API for {url}: {exc.reason}") from exc


def fetch_issue(repository: str, issue_number: int) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    base = f"https://api.github.com/repos/{repository}"
    token = os.environ.get("GITHUB_TOKEN")
    issue = _request_json(f"{base}/issues/{issue_number}", token)
    comments: list[dict[str, Any]] = []
    page = 1
    while True:
        chunk = _request_json(f"{base}/issues/{issue_number}/comments?per_page=100&page={page}", token)
        if not isinstance(chunk, list):
            raise PreflightError("unexpected GitHub comments response")
        comments.extend(chunk)
        if len(chunk) < 100:
            break
        page += 1
    return issue, comments


def extract_next_row(texts: list[str]) -> tuple[int, str, str | None]:
    # Manual assessment boards are snapshots, not an append-only source of NEXT
    # rows. Only the newest board is authoritative. Falling back through old
    # snapshots after a terminal board would resurrect a completed row.
    latest_board = next(
        (text for text in reversed(texts) if BOARD_HEADING.search(text)),
        None,
    )
    if latest_board is None:
        raise PreflightError("no Manual assessment board was found")
    matches = [
        (match, match.group("ref"))
        for match in BOARD_ROW.finditer(latest_board)
    ] + [
        (match, None)
        for match in COMPACT_BOARD_ROW.finditer(latest_board)
    ]
    if not matches:
        raise PreflightError("latest Manual assessment board has no row marked NEXT")
    if len(matches) != 1:
        raise PreflightError("latest Manual assessment board has multiple NEXT rows")
    match, review_ref = matches[0]
    return int(match.group("row")), match.group("project").strip(), review_ref


def extract_candidate(issue_body: str, row_number: int,
                      review_ref: str | None) -> tuple[str, str, str]:
    candidates = [match for match in CANDIDATE_ROW.finditer(issue_body)
                  if int(match.group("row")) == row_number]
    if len(candidates) != 1:
        raise PreflightError(
            f"expected exactly one frozen candidate row {row_number}, found {len(candidates)}"
        )
    match = candidates[0]
    frozen_ref = match.group("ref")
    if review_ref is not None and frozen_ref != review_ref:
        raise PreflightError(
            f"row {row_number} board ref {review_ref} disagrees with frozen candidate ref {frozen_ref}"
        )
    return match.group("project").strip(), match.group("repository").strip(), frozen_ref


def _intake_ids(api: GitHubAPI, index: str, body: str, project: str,
                repository: str, ref: str) -> tuple[int, ...]:
    ids = recorded_ids(body, project)
    sources = source_candidate_batches(body)
    if not sources:
        return ids
    if len(sources) > 1:
        raise ReviewRequired("Conflicting frozen intake links " + ", ".join(f"#{n}" for n in sources), [])
    number = sources[0]
    try:
        issue = api.get(f"/repos/{normalize_repo(index)}/issues/{number}")
    except GitHubAPIError as exc:
        if exc.status_code in (404, 410, 451):
            raise ReviewRequired(f"Frozen intake #{number} unavailable", []) from exc
        raise PreflightError(f"GitHub intake lookup failed: {exc}") from exc
    if (not isinstance(issue, dict) or issue.get("number") != number or "pull_request" in issue
            or not isinstance(issue.get("body"), str)):
        raise ReviewRequired(f"Cannot confirm frozen intake #{number}", [])
    original = issue["body"]
    matches = [label for label, name, pin in candidate_details(original)
               if name.casefold() == repository.casefold() and pin == ref]
    if len(matches) != 1 or matches[0].casefold() != project.casefold():
        raise ReviewRequired(f"Check project, repository and revision in frozen intake #{number}", [])
    return tuple(sorted(set(ids).union(recorded_ids(original, project))))


def build_envelope(
    issue_number: int,
    issue: dict[str, Any],
    comments: list[dict[str, Any]],
    root: Path = ROOT,
    contract_path: Path = ACTIVE_CONTRACT,
    *,
    api: GitHubAPI | None = None,
    index: str = DEFAULT_REPOSITORY,
) -> TaskEnvelope | IdentityReview:
    title = str(issue.get("title") or "").strip()
    body = str(issue.get("body") or "")
    if not title.startswith("[Assessment batch]"):
        raise PreflightError(f"issue #{issue_number} is not an [Assessment batch]: {title or '<untitled>'}")

    texts = [body] + [str(comment.get("body") or "") for comment in comments]
    row_number, board_project, review_ref = extract_next_row(texts)
    candidate_project, repository, frozen_ref = extract_candidate(body, row_number, review_ref)
    if candidate_project.casefold() != board_project.casefold():
        raise PreflightError(
            f"row {row_number} project mismatch: board={board_project!r}, candidate={candidate_project!r}"
        )

    profile, methodology = read_active_contract(contract_path)
    expected_ids = ()
    try:
        if api is not None:
            expected_ids = _intake_ids(api, index, body, candidate_project, repository, frozen_ref)
        assessment_path, state = resolve_assessment_path(
            root, candidate_project, repository, api=api, review_ref=frozen_ref,
            expected_ids=expected_ids,
        )
    except ReviewRequired as exc:
        return IdentityReview(
            issue_number=issue_number, row=row_number, project=candidate_project,
            repository=repository, review_ref=frozen_ref, reason=str(exc),
            related_records=exc.related,
            github_repository_id=exc.live.id if exc.live else None,
            current_repository=exc.live.name if exc.live else None,
            recorded_repository_ids=expected_ids,
        )

    return TaskEnvelope(
        issue_number=issue_number,
        issue_title=title,
        task_type="standalone-assessment",
        row=row_number,
        project=candidate_project,
        repository=repository,
        review_ref=frozen_ref,
        assessment_path=assessment_path,
        assessment_path_state=state,
        profile_version=profile,
        methodology_version=methodology,
    )


def render_text(task: TaskEnvelope | IdentityReview) -> str:
    if isinstance(task, IdentityReview):
        return "\n".join([
            f"Separate identity review for #{task.issue_number} row {task.row} — {task.project}",
            f"Frozen source: {task.repository} @ {task.review_ref}",
            f"Reason: {task.reason}",
            f"Recorded repository IDs: {', '.join(map(str, task.recorded_repository_ids)) or 'unconfirmed'}",
            f"Current repository: {task.current_repository or 'unconfirmed'} "
            f"(ID {task.github_repository_id or 'unconfirmed'})",
            f"Related records: {', '.join(task.related_records) or 'none identified'}",
            "Check the GitHub ID and harness boundary before retrying this row.",
            "Leave the assessment, frozen source and board unchanged.",
        ])
    return "\n".join(
        [
            "Assessment preflight",
            f"issue: #{task.issue_number} — {task.issue_title}",
            f"task: {task.task_type}",
            f"NEXT row: {task.row} — {task.project}",
            f"repository: {task.repository}",
            f"frozen review_ref: {task.review_ref}",
            f"assessment path: {task.assessment_path} ({task.assessment_path_state})",
            f"active contract: Profile {task.profile_version} / Methodology {task.methodology_version}",
            "",
            "Read before semantic work:",
            "- https://github.com/opensiro/vsm-harness-profile/tree/main",
            "- https://github.com/opensiro/vsm-harness-skills/tree/main",
            "- the current assessment batch issue and Manual assessment board",
            "",
            "Task boundary:",
            "- assess only the current NEXT row",
            "- do not silently repin the frozen review_ref",
            "- fix the first-party system boundary before functional mapping",
            "- map organizational function first; classify autonomy second",
            "- do not advance the board unless the task explicitly grants that authority",
            "",
            "Final gates:",
            f"- python ../vsm-harness-skills/scripts/check_assessment_contract.py {task.assessment_path}",
            "- python scripts/render_tldr.py",
            "- python scripts/check_index.py",
        ]
    )


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("issue_number", type=int, help="assessment batch issue number")
    parser.add_argument("--repository", default=DEFAULT_REPOSITORY, help="GitHub repository owner/name")
    parser.add_argument("--json", action="store_true", dest="as_json", help="emit machine-readable JSON")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv if argv is not None else sys.argv[1:])
    try:
        issue, comments = fetch_issue(args.repository, args.issue_number)
        task = build_envelope(args.issue_number, issue, comments,
                              api=GitHubAPI(os.environ.get("GITHUB_TOKEN")), index=args.repository)
    except (PreflightError, OSError, csv.Error, ValueError) as exc:
        print(f"assessment preflight failed: {exc}", file=sys.stderr)
        return 2

    if args.as_json:
        print(json.dumps(asdict(task), indent=2, sort_keys=True))
    else:
        print(render_text(task))
    return 3 if isinstance(task, IdentityReview) else 0


if __name__ == "__main__":
    raise SystemExit(main())
