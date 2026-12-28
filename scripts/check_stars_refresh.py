#!/usr/bin/env python3
"""Check a captured GitHub stars refresh against local Git objects before PR review."""
from __future__ import annotations

import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import github_stars as stars

OUTPUTS = (stars.JSON_PATH, stars.DOC_PATH, stars.SVG_PATH)
IDENTITY = ("harness_id", "project_name", "repository")
JOB_STEPS = {
    "Refresh point-in-time GitHub stars": "success",
    "Check deterministic outputs and unit tests": "success",
    "Propose external analytics refresh (no direct main mutation)": "failure",
}


def utc(value: str) -> datetime:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", value):
        raise ValueError("expected a UTC observation time with second precision")
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")


def check(root: Path, base: str, candidate: str, source: str) -> dict:
    """Read pinned trees only. Never check out a candidate or execute its code."""
    def git(*args: str) -> str:
        return subprocess.check_output(
            ["git", "--no-replace-objects", *args], cwd=root,
            env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
        ).decode("utf-8")

    def read(commit: str, path: str) -> str:
        return git("cat-file", "blob", f"{commit}:{path}")

    for sha in (base, candidate, source):
        if not re.fullmatch("[0-9a-f]{40}", sha) or git("cat-file", "-t", sha).strip() != "commit":
            raise ValueError("supply full local Index commit IDs")
    if git("rev-list", "--parents", "-1", candidate).split() != [candidate, source]:
        raise ValueError("expected one refresh commit directly on the supplied source")
    try:
        git("merge-base", "--is-ancestor", source, base)
    except subprocess.CalledProcessError as exc:
        if exc.returncode != 1:
            raise
        raise ValueError("the refresh source must be in the base history")
    paths = git("diff", "--no-renames", "--name-only", "-z", source, candidate, "--")
    if set(paths.rstrip("\0").split("\0")) != set(OUTPUTS):
        raise ValueError("refresh must change exactly the three GitHub stars outputs")
    tree = git("ls-tree", candidate, "--", *OUTPUTS).splitlines()
    if len(tree) != len(OUTPUTS) or any(not row.startswith("100644 blob ") for row in tree):
        raise ValueError("expected three regular, non-executable files")

    raw = read(candidate, stars.JSON_PATH)
    snapshot = json.loads(raw)
    if (set(snapshot) != {"schema_version", "source", "cohort", "source_commit",
                          "started_at_utc", "finished_at_utc", "records"}
            or type(snapshot["schema_version"]) is not int or snapshot["schema_version"] != 1
            or snapshot["source"] != stars.SOURCE or snapshot["cohort"] != stars.COHORT
            or snapshot["source_commit"] != source
            or raw != json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n"):
        raise ValueError("unexpected snapshot format or source commit")
    start, finish = utc(snapshot["started_at_utc"]), utc(snapshot["finished_at_utc"])
    published = json.loads(read(base, stars.JSON_PATH))
    if start > finish or start <= utc(published["finished_at_utc"]):
        raise ValueError("reversed observation window or refresh not strictly newer than the base")
    if git("diff", "--name-only", source, base, "--", *OUTPUTS):
        raise ValueError("stars files changed on the base since collection started")

    cohort = stars.included_cohort(read(source, "data/catalog.psv"), read(source, "data/signatures.psv"))
    records = snapshot["records"]
    if not isinstance(records, list) or len(records) != len(cohort):
        raise ValueError("snapshot size differs from the included cohort")
    for pos, (entry, row) in enumerate(zip(records, cohort, strict=True), 1):
        if (not isinstance(entry, dict) or set(entry) != {*IDENTITY, "stars", "fetch_status"}
                or any(entry[key] != row[key] for key in IDENTITY)):
            raise ValueError(f"snapshot differs from the included cohort at row {pos}")
    if not any(r["stars"] is not None for r in records):
        raise ValueError("no observed star counts")
    summary = stars.summarize(snapshot)
    for path, render in ((stars.DOC_PATH, stars.markdown), (stars.SVG_PATH, stars.svg)):
        if read(candidate, path) != render(snapshot, summary):
            raise ValueError(f"{path} differs from the rendered snapshot")
    return {"base": base, "candidate": candidate, "source": source,
            "started_at_utc": snapshot["started_at_utc"], "finished_at_utc": snapshot["finished_at_utc"],
            "included": len(records), "observed": summary["counted"],
            "unavailable": [row["harness_id"] for row in summary["unavailable"]]}


def check_job(root: Path, base: str, candidate: str, job: dict) -> dict:
    """Bind the candidate to a particular failed submission, even if two runs share a source."""
    if (not isinstance(job, dict)
            or any(type(job.get(k)) is not int or job[k] < 1 for k in ("id", "run_id", "run_attempt"))
            or job.get("html_url") != (
                f"https://github.com/opensiro/vsm-harness-index/actions/runs/{job['run_id']}/job/{job['id']}")
            or job.get("workflow_name") != "GitHub stars snapshot" or job.get("name") != "refresh"
            or job.get("head_branch") != "main" or job.get("status") != "completed"
            or job.get("conclusion") != "failure" or not isinstance(job.get("steps"), list)):
        raise ValueError("expected a failed Index stars refresh job on main")
    steps = [s for s in job["steps"] if s["name"] in JOB_STEPS]
    if ([(s["name"], s["conclusion"]) for s in steps] != list(JOB_STEPS.items())
            or any(s["status"] != "completed" for s in steps)):
        raise ValueError("expected successful collection and validation followed by a failed PR step")
    result = check(root, base, candidate, job["head_sha"])
    if not (utc(steps[0]["started_at"]) <= utc(result["started_at_utc"])
            <= utc(result["finished_at_utc"]) <= utc(steps[0]["completed_at"])):
        raise ValueError("observation falls outside this job's collection step")
    return {**result, "job": job["html_url"], "attempt": job["run_attempt"]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="current Index main commit")
    parser.add_argument("--candidate", required=True, help="refresh branch commit")
    parser.add_argument("--job", required=True, metavar="FILE",
                        help="GitHub REST job JSON from the failed PR step, or - for stdin")
    args = parser.parse_args()
    try:
        job = json.load(sys.stdin) if args.job == "-" else json.loads(Path(args.job).read_text(encoding="utf-8"))
        result = check_job(Path.cwd(), args.base, args.candidate, job)
    except (OSError, subprocess.CalledProcessError, KeyError, TypeError, ValueError) as exc:
        print(f"Cannot verify stars refresh: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
