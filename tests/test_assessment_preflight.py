import importlib.util
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from functools import partial
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
SPEC = importlib.util.spec_from_file_location(
    "assessment_preflight", ROOT / "scripts" / "assessment_preflight.py"
)
assert SPEC and SPEC.loader
preflight = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = preflight
SPEC.loader.exec_module(preflight)


ISSUE = {
    "title": "[Assessment batch] Multi-agent runtime/orchestration harnesses 07 — IronClaw, ZeroClaw",
    "body": """## Frozen candidate set

| # | Project | Canonical repository | Review ref | Role / why in scope |
| ---: | --- | --- | --- | --- |
| 1 | IronClaw | `nearai/ironclaw` | `b0b999d96781516ee05e6ba961d6f3ead900da96` | runtime |
| 2 | ZeroClaw | `zeroclaw-labs/zeroclaw` | `757db6c356c61861256a87222e30c7c92e8f166f` | runtime |
""",
}

COMMENTS = [
    {
        "body": """## Manual assessment board — runtime/orchestration batch 07

| # | Project | Frozen ref | State |
| ---: | --- | --- | --- |
| 1 | IronClaw | `b0b999d96781516ee05e6ba961d6f3ead900da96` | **NEXT** |
| 2 | ZeroClaw | `757db6c356c61861256a87222e30c7c92e8f166f` | QUEUED |
"""
    }
]


class AssessmentPreflightTests(unittest.TestCase):
    def test_extracts_current_next_and_frozen_candidate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            contract = root / "active-contract.psv"
            contract.write_text(
                "profile_version|methodology_version\n0.2.3|0.3.5\n", encoding="utf-8"
            )
            task = preflight.build_envelope(
                159, ISSUE, COMMENTS, root=root, contract_path=contract
            )

        self.assertEqual(task.row, 1)
        self.assertEqual(task.project, "IronClaw")
        self.assertEqual(task.repository, "nearai/ironclaw")
        self.assertEqual(task.review_ref, "b0b999d96781516ee05e6ba961d6f3ead900da96")
        self.assertEqual(task.assessment_path, "assessments/ironclaw.md")
        self.assertEqual(task.assessment_path_state, "new")
        self.assertEqual(task.profile_version, "0.2.3")
        self.assertEqual(task.methodology_version, "0.3.5")

    def test_existing_repository_keeps_frozen_batch_identity_and_ref(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            contract = root / "active-contract.psv"
            contract.write_text(
                "profile_version|methodology_version\n0.2.4|0.3.10\n", encoding="utf-8"
            )
            previous = root / "assessments" / "ir" / "iron-claw-nearai.md"
            previous.parent.mkdir(parents=True)
            previous.write_text(
                "---\nharness_id: iron-claw-nearai\nrepository: https://github.com/NearAI/IronClaw\n"
                "status: proposed\nreview_ref: " + "9" * 40 + "\n---\n",
                encoding="utf-8",
            )
            task = preflight.build_envelope(
                159, ISSUE, COMMENTS, root=root, contract_path=contract
            )
            self.assertEqual(task.assessment_path, "assessments/ir/iron-claw-nearai.md")
            self.assertEqual(task.assessment_path_state, "existing")
            self.assertEqual(task.repository, "nearai/ironclaw")
            self.assertEqual(task.review_ref, "b0b999d96781516ee05e6ba961d6f3ead900da96")

    def test_incomplete_or_ambiguous_headers_cannot_allocate_another_record(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = root / "assessments" / "historic.md"
            path.parent.mkdir()
            for header in (
                "---\nrepository: https://github.com/example/a\n",
                "---\nharness_id: historic\n---\n",
                "---\nrepository: example/a\nrepository: example/b\n---\n",
            ):
                with self.subTest(header=header):
                    path.write_text(header, encoding="utf-8")
                    with self.assertRaises(preflight.PreflightError):
                        preflight.resolve_assessment_path(root, "Fresh name", "example/a")

    def test_sha256_frozen_ref_and_board(self):
        old = "b0b999d96781516ee05e6ba961d6f3ead900da96"
        ref = "a" * 64
        issue = dict(ISSUE, body=ISSUE["body"].replace(old, ref))
        comments = [{"body": COMMENTS[0]["body"].replace(old, ref)}]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            contract = root / "active-contract.psv"
            contract.write_text("profile_version|methodology_version\n0.2.4|0.3.8\n")
            task = preflight.build_envelope(159, issue, comments, root=root, contract_path=contract)
            self.assertEqual(task.review_ref, ref)
            with self.assertRaises(preflight.PreflightError):
                preflight.build_envelope(159, issue, [{"body": comments[0]["body"].replace(ref, ref[:40])}], root=root, contract_path=contract)

    def test_occupied_project_slug_uses_owner_qualified_path(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "assessments").mkdir()
            (root / "assessments/agent-os.md").write_text(
                "repository: https://github.com/andrewgolovanov/agent-os\n"
            )
            self.assertEqual(
                preflight.resolve_assessment_path(root, "Agent OS", "earthwalker17/agent-os"),
                ("assessments/earthwalker17-agent-os.md", "new"),
            )
            (root / "assessments/earthwalker17-agent-os.md").write_text(
                "repository: https://github.com/earthwalker17/agent-os\n"
            )
            self.assertEqual(
                preflight.resolve_assessment_path(root, "Agent OS", "earthwalker17/agent-os"),
                ("assessments/earthwalker17-agent-os.md", "existing"),
            )

    def test_occupied_owner_qualified_slug_fails_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "assessments").mkdir()
            for name in ("agent-os", "earthwalker17-agent-os"):
                (root / "assessments" / f"{name}.md").write_text(
                    "repository: https://github.com/different/project\n"
                )
            with self.assertRaisesRegex(preflight.PreflightError, "slug collision"):
                preflight.resolve_assessment_path(root, "Agent OS", "earthwalker17/agent-os")

    def test_rejects_board_ref_drift(self):
        comments = [{"body": COMMENTS[0]["body"].replace(
            "b0b999d96781516ee05e6ba961d6f3ead900da96",
            "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
        )}]
        with tempfile.TemporaryDirectory() as temp:
            contract = Path(temp) / "active-contract.psv"
            contract.write_text(
                "profile_version|methodology_version\n0.2.3|0.3.5\n", encoding="utf-8"
            )
            with self.assertRaises(preflight.PreflightError):
                preflight.build_envelope(
                    159, ISSUE, comments, root=Path(temp), contract_path=contract
                )

    def test_rejects_issue_without_next(self):
        with self.assertRaises(preflight.PreflightError):
            preflight.extract_next_row(["## Manual assessment board\n| 1 | IronClaw | `b0b999d96781516ee05e6ba961d6f3ead900da96` | QUEUED |"])

    def test_compact_board_resolves_ref_only_from_frozen_map(self):
        compact = """## Manual assessment board

| # | Project | Status |
| ---: | --- | --- |
| 1 | IronClaw | ADMITTED |
| 2 | ZeroClaw | **NEXT** |
"""
        with tempfile.TemporaryDirectory() as temp:
            contract = Path(temp) / "active-contract.psv"
            contract.write_text(
                "profile_version|methodology_version\n0.2.4|0.3.7\n", encoding="utf-8"
            )
            task = preflight.build_envelope(
                159, ISSUE, [{"body": compact}], root=Path(temp), contract_path=contract
            )
        self.assertEqual(task.row, 2)
        self.assertEqual(task.repository, "zeroclaw-labs/zeroclaw")
        self.assertEqual(task.review_ref, "757db6c356c61861256a87222e30c7c92e8f166f")

    def test_compact_board_project_mismatch_fails_closed(self):
        compact = "## Manual assessment board\n| 1 | Wrong Project | **NEXT** |"
        with self.assertRaisesRegex(preflight.PreflightError, "project mismatch"):
            preflight.build_envelope(159, ISSUE, [{"body": compact}])

    def test_multiple_next_rows_fail_closed_in_compact_board(self):
        compact = """## Manual assessment board
| 1 | IronClaw | **NEXT** |
| 2 | ZeroClaw | **NEXT** |
"""
        with self.assertRaisesRegex(preflight.PreflightError, "multiple NEXT"):
            preflight.extract_next_row([compact])

    def test_duplicate_frozen_candidate_row_fails_closed(self):
        duplicated = ISSUE["body"] + (
            "| 2 | Another | `elsewhere/project` | "
            "`757db6c356c61861256a87222e30c7c92e8f166f` | duplicate |\n"
        )
        with self.assertRaisesRegex(preflight.PreflightError, "exactly one frozen"):
            preflight.extract_candidate(duplicated, 2, None)

    def test_checkpoint_mention_does_not_shadow_actual_board(self):
        checkpoint = """## Row 1 follow-up — review gate

**Manual assessment board remains unchanged:** 0/10 terminal;
Impulse row 1 NEXT; all remaining rows WAITING. This is not a new snapshot.
"""
        result = preflight.extract_next_row([COMMENTS[0]["body"], checkpoint])
        self.assertEqual(result[0], 1)
        self.assertEqual(result[1], "IronClaw")

    def test_non_board_heading_does_not_shadow_snapshot(self):
        note = "## Manual assessment board remains unchanged\n\nNo new row admitted."
        self.assertEqual(preflight.extract_next_row([COMMENTS[0]["body"], note])[0], 1)

    def test_terminal_latest_board_does_not_fall_back_to_stale_next(self):
        terminal = """## Manual assessment board — runtime/orchestration batch 07 — COMPLETE\n\n| # | Project | Frozen ref | State |\n| ---: | --- | --- | --- |\n| 1 | IronClaw | `b0b999d96781516ee05e6ba961d6f3ead900da96` | DONE |\n| 2 | ZeroClaw | `757db6c356c61861256a87222e30c7c92e8f166f` | DONE |\n\nQueue complete. No `NEXT` row remains.\n"""
        with self.assertRaisesRegex(
            preflight.PreflightError,
            "latest Manual assessment board has no row marked NEXT",
        ):
            preflight.extract_next_row([COMMENTS[0]["body"], terminal])


class RepositoryReviewTests(unittest.TestCase):
    repository = "nearai/ironclaw"
    revision = "b0b999d96781516ee05e6ba961d6f3ead900da96"
    created = "2026-03-10T01:02:03Z"

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "data").mkdir()
        self.catalog = self.root / "data/catalog.psv"
        self.catalog.write_text("repository|repository_created_at\n", encoding="utf-8")
        self.contract = self.root / "data/active-contract.psv"
        self.contract.write_text("profile_version|methodology_version\n0.2.4|0.3.10\n", encoding="utf-8")
        self.api = mock.Mock(spec=preflight.GitHubAPI)
        self.api.get.side_effect = self.read
        self.repositories = mock.Mock(return_value=self.metadata(self.repository))
        self.commits = mock.Mock(return_value={"sha": self.revision})
        self.issues = mock.Mock()

    def read(self, path):
        if "/git/commits/" in path:
            return self.commits(path)
        if "/issues/" in path:
            return self.issues(path)
        return self.repositories(path)

    def metadata(self, name, number=42, **changes):
        return dict({"id": number, "full_name": name, "created_at": self.created,
                     "private": False, "fork": False}, **changes)

    def record(self, name, repository, *, project="IronClaw", catalog=True):
        path = self.root / "assessments" / name[:2] / (name + ".md")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"---\nharness_id: {name}\nproject_name: {project}\n"
                        f"repository: https://github.com/{repository}\n"
                        f"review_ref: {self.revision}\n---\n", encoding="utf-8")
        if catalog:
            with self.catalog.open("a", encoding="utf-8") as handle:
                handle.write(f"https://github.com/{repository}|{self.created}\n")

    def build(self, issue=ISSUE, comments=COMMENTS):
        return preflight.build_envelope(159, issue, comments, root=self.root,
                                        contract_path=self.contract, api=self.api)

    def test_same_id_and_subject_after_transfer_keep_the_existing_history(self):
        self.record("iron-claw", "former/project")
        task = self.build()
        self.assertEqual(task.assessment_path, "assessments/ir/iron-claw.md")
        self.assertEqual(task.assessment_path_state, "existing")
        self.assertEqual((task.repository, task.review_ref), (self.repository, self.revision))
        self.assertEqual(self.repositories.call_args_list,
                         [mock.call("/repos/nearai/ironclaw"), mock.call("/repos/former/project")])
        self.commits.assert_called_once_with(f"/repositories/42/git/commits/{self.revision}")

    def test_same_name_new_id_requires_review_before_any_target_is_offered(self):
        issue = dict(ISSUE, body=ISSUE["body"] + "\nSource candidate batch: #12")
        self.issues.return_value = {
            "number": 12,
            "body": ISSUE["body"] + "\nStable GitHub repository IDs: IronClaw `10`; ZeroClaw `11`.",
        }
        report = self.build(issue)
        self.assertEqual(report.task_type, "identity-review")
        self.assertEqual(report.recorded_repository_ids, (10,))
        self.assertEqual(report.github_repository_id, 42)
        self.assertNotIn("assessment_path", vars(report))
        self.issues.assert_called_once_with("/repos/opensiro/vsm-harness-index/issues/12")
        self.commits.assert_not_called()

    def test_missing_part_of_an_id_list_does_not_assign_the_next_projects_id(self):
        issue = dict(ISSUE, body=ISSUE["body"] + "\nStable GitHub repository IDs: ZeroClaw `11`.")
        self.assertEqual(self.build(issue).assessment_path_state, "new")
        self.commits.assert_called_once_with(f"/repositories/42/git/commits/{self.revision}")

    def test_linked_source_must_identify_the_same_frozen_project(self):
        issue = dict(ISSUE, body=ISSUE["body"] + "\nSource candidate batch: #12")
        for body in ("", ISSUE["body"].replace("IronClaw", "Other"),
                     ISSUE["body"].replace(self.revision, "f" * 40)):
            self.issues.return_value = {"number": 12, "body": body}
            with self.subTest(body=body):
                result = self.build(issue)
                self.assertEqual(result.task_type, "identity-review")
                self.assertIn("#12", result.reason)
        self.repositories.assert_not_called()

    def test_conflicting_intakes_stay_separate_without_choosing_one(self):
        issue = dict(ISSUE, body=ISSUE["body"] + "\nSource candidate batch: #12\nSource candidate intake: #13")
        result = self.build(issue)
        self.assertIsInstance(result, preflight.IdentityReview)
        self.assertIn("#12, #13", result.reason)
        self.api.get.assert_not_called()

    def test_controller_cannot_replace_the_id_in_the_frozen_intake(self):
        issue = dict(ISSUE, body=ISSUE["body"] +
                     "\nSource candidate batch: #12\nStable GitHub repository IDs: IronClaw `42`.")
        self.issues.return_value = {
            "number": 12, "body": ISSUE["body"] + "\nStable GitHub repository IDs: IronClaw `31`."
        }
        result = self.build(issue)
        self.assertEqual(result.recorded_repository_ids, (31, 42))
        self.assertEqual(result.github_repository_id, 42)
        self.assertNotIn("assessment_path", vars(result))
        self.commits.assert_not_called()

    def test_missing_or_invalid_intake_needs_review_and_transient_failures_retry(self):
        issue = dict(ISSUE, body=ISSUE["body"] + "\nSource candidate batch: #12")
        for data in (None, {"number": 13, "body": ISSUE["body"]},
                     {"number": 12, "body": ISSUE["body"], "pull_request": {}}):
            self.issues.return_value = data
            with self.subTest(data=data):
                self.assertIsInstance(self.build(issue), preflight.IdentityReview)
        self.issues.side_effect = preflight.GitHubAPIError("missing", status_code=404)
        self.assertIsInstance(self.build(issue), preflight.IdentityReview)
        self.issues.side_effect = preflight.GitHubAPIError("retry", status_code=503)
        with self.assertRaisesRegex(preflight.PreflightError, "intake lookup failed"):
            self.build(issue)
        self.repositories.assert_not_called()

    def test_confirmed_rename_and_linked_intake_keep_the_frozen_address(self):
        issue = dict(ISSUE, body=ISSUE["body"] + "\nSource candidate batch: #12")
        self.issues.return_value = {
            "number": 12, "body": ISSUE["body"] + "\nStable GitHub repository IDs: IronClaw `42`."
        }
        self.repositories.return_value = self.metadata("new-owner/new-name")
        result = self.build(issue)
        self.assertEqual((result.repository, result.review_ref), (self.repository, self.revision))
        self.commits.assert_called_once_with(f"/repositories/42/git/commits/{self.revision}")

    def test_unavailable_frozen_revision_never_replaces_a_new_or_existing_record(self):
        for state in ("new", "existing"):
            if state == "existing":
                self.record("ironclaw", self.repository)
            for status in (404, 409, 410, 422, 451):
                self.commits.side_effect = preflight.GitHubAPIError("missing", status_code=status)
                with self.subTest(state=state, status=status):
                    result = self.build()
                    self.assertIn(str(status), result.reason)
                    self.assertEqual(result.task_type, "identity-review")
                    self.assertEqual(result.review_ref, self.revision)
                    self.assertNotIn("assessment_path", vars(result))
        self.commits.side_effect = preflight.GitHubAPIError("retry", status_code=503)
        with self.assertRaisesRegex(preflight.PreflightError, "commit lookup failed"):
            self.build()

    def test_complete_source_revision_is_required_even_for_long_ids(self):
        long_ref = "b" * 64
        issue = dict(ISSUE, body=ISSUE["body"].replace(self.revision, long_ref))
        comments = [{"body": COMMENTS[0]["body"].replace(self.revision, long_ref)}]
        for data in (None, {}, {"sha": long_ref[:40]}, {"sha": "a" * 64}):
            self.commits.return_value = data
            with self.subTest(data=data):
                self.assertEqual(self.build(issue, comments).task_type, "identity-review")
        self.commits.return_value = {"sha": long_ref}
        self.assertEqual(self.build(issue, comments).review_ref, long_ref)

    def test_redirect_of_frozen_name_cannot_repin_the_row(self):
        self.record("iron-claw", self.repository)
        self.repositories.return_value = self.metadata("new-owner/new-name")
        task = self.build()
        self.assertEqual(task.repository, self.repository)
        self.assertEqual(task.review_ref, self.revision)
        self.assertEqual(task.assessment_path_state, "existing")

    def test_inconsistent_redirect_keeps_the_candidate_under_review(self):
        self.record("iron-claw", self.repository)
        self.repositories.side_effect = [self.metadata("org/current"), self.metadata("org/current", 76)]
        result = self.build()
        self.assertIsInstance(result, preflight.IdentityReview)
        self.assertEqual(result.github_repository_id, 42)
        self.assertNotIn("assessment_path", vars(result))

    def test_an_unavailable_alias_does_not_discard_the_candidate_identity(self):
        self.record("iron-claw", "former/project")
        self.repositories.side_effect = [self.metadata(self.repository),
                                    preflight.GitHubAPIError("missing", status_code=404)]
        result = self.build()
        self.assertEqual(result.github_repository_id, 42)
        self.assertEqual(result.current_repository, self.repository)
        self.assertEqual(result.related_records, ["iron-claw"])
        self.assertIn("former/project", result.reason)

    def test_fork_with_same_label_pin_and_creation_time_stays_separate(self):
        self.record("ironclaw", "upstream/ironclaw")
        self.repositories.side_effect = [
            self.metadata(self.repository, 43, fork=True, parent={"id": 42}),
            self.metadata("upstream/ironclaw", 42),
        ]
        task = self.build()
        self.assertEqual(task.assessment_path_state, "new")
        self.assertEqual(task.assessment_path, "assessments/ne/nearai-ironclaw.md")

    def test_proposed_record_without_catalog_date_uses_id_not_shared_commit(self):
        self.record("old", "former/repo", catalog=False)
        self.assertEqual(self.build().assessment_path_state, "existing")
        self.repositories.side_effect = [self.metadata(self.repository), self.metadata("former/repo", 73)]
        self.assertEqual(self.build().assessment_path_state, "new")

    def test_sibling_forks_get_separate_paths_before_either_is_written(self):
        self.repositories.side_effect = [
            self.metadata("red/ironclaw", 60, fork=True, parent={"id": 42}),
            self.metadata("blue/ironclaw", 61, fork=True, parent={"id": 42}),
        ]
        for owner in ("red", "blue"):
            issue = dict(ISSUE, body=ISSUE["body"].replace(self.repository, owner + "/ironclaw"))
            task = self.build(issue)
            self.assertEqual(task.assessment_path, f"assessments/{owner}-ironclaw.md")
            self.assertEqual(task.assessment_path_state, "new")
        self.assertFalse((self.root / "assessments").exists())

    def test_reused_name_requires_review(self):
        self.record("old", self.repository)
        self.repositories.return_value = self.metadata(self.repository, created_at="2026-12-01T01:02:03Z")
        result = self.build()
        self.assertIsInstance(result, preflight.IdentityReview)
        self.assertEqual(result.related_records, ["old"])

    def test_reassigned_old_address_does_not_conceal_a_transfer(self):
        self.record("old", "former/repo")
        self.repositories.side_effect = [self.metadata(self.repository),
                                    self.metadata("former/repo", 76, created_at="2026-11-02T03:04:05Z")]
        self.assertIsInstance(self.build(), preflight.IdentityReview)

    def test_changed_subject_at_same_address_is_not_an_automatic_match(self):
        self.record("another", self.repository, project="Second harness")
        result = self.build()
        self.assertIsInstance(result, preflight.IdentityReview)
        self.assertEqual(result.github_repository_id, 42)
        self.assertEqual(result.related_records, ["another"])
        self.assertNotIn("assessment_path", vars(result))

    def test_multiple_records_for_one_id_produce_only_a_review(self):
        self.record("first", "former/repo")
        self.record("second", self.repository)
        result = self.build()
        self.assertEqual(result.task_type, "identity-review")
        self.assertEqual(result.related_records, ["first", "second"])
        self.assertEqual(result.current_repository, self.repository)
        self.assertNotIn("assessment_path", vars(result))
        self.assertNotIn("Final gates", preflight.render_text(result))

    def test_ambiguous_catalog_address_is_scoped_to_its_subject(self):
        self.record("one", self.repository)
        self.record("two", self.repository)
        result = self.build()
        self.assertIsInstance(result, preflight.IdentityReview)
        self.assertEqual(result.related_records, ["one", "two"])
        self.repositories.return_value = self.metadata("unrelated/ironclaw", 71,
                                                  created_at="2026-04-04T00:00:00Z")
        other = dict(ISSUE, body=ISSUE["body"].replace(self.repository, "unrelated/ironclaw"))
        self.assertEqual(self.build(other).assessment_path_state, "new")

    def test_occupied_fork_path_never_falls_back_to_parent_or_overwrite(self):
        self.record("nearai-ironclaw", "another/ironclaw")
        self.repositories.side_effect = [
            self.metadata(self.repository, 43, fork=True),
            self.metadata("another/ironclaw", 42),
        ]
        result = self.build()
        self.assertEqual(result.task_type, "identity-review")
        self.assertEqual(result.related_records, ["nearai-ironclaw"])
        self.assertNotIn("assessment_path", vars(result))

    def test_unavailable_source_cannot_create_or_replace_an_assessment(self):
        self.record("existing", self.repository)
        self.repositories.side_effect = preflight.GitHubAPIError("missing", status_code=404)
        result = self.build()
        self.assertIsInstance(result, preflight.IdentityReview)
        self.assertEqual((result.row, result.repository, result.review_ref),
                         (1, self.repository, self.revision))
        self.assertIn("404", result.reason)
        self.assertEqual(result.related_records, ["existing"])
        self.assertNotIn("assessment_path", vars(result))
        self.repositories.side_effect = None
        self.assertEqual(self.build().assessment_path_state, "existing")

    def test_invalid_identity_does_not_offer_a_path(self):
        for data in (None, {}, self.metadata(self.repository, True),
                     self.metadata(self.repository, private=True),
                     self.metadata(self.repository, created_at="unknown"),
                     self.metadata(self.repository, fork="false")):
            with self.subTest(data=data):
                self.repositories.return_value = data
                self.assertIsInstance(self.build(), preflight.IdentityReview)

    def test_transient_api_failure_is_a_retry_not_a_review_or_assignment(self):
        self.repositories.side_effect = preflight.GitHubAPIError("rate limited", status_code=429)
        with self.assertRaisesRegex(preflight.PreflightError, "lookup failed"):
            self.build()

    def test_invalid_board_never_triggers_identity_lookup(self):
        with self.assertRaisesRegex(preflight.PreflightError, "no row marked NEXT"):
            self.build(comments=[{"body": "## Manual assessment board\nFinished."}])
        self.api.get.assert_not_called()

    def test_cli_review_is_distinct_from_a_task_and_does_not_advance_the_board(self):
        before = json.dumps([ISSUE, COMMENTS])
        output = io.StringIO()
        failure = preflight.GitHubAPIError("unavailable", status_code=404)
        local = partial(preflight.build_envelope, root=self.root, contract_path=self.contract)
        with mock.patch.object(preflight, "build_envelope", local), \
                mock.patch.object(preflight, "fetch_issue", return_value=(ISSUE, COMMENTS)), \
                mock.patch.object(preflight.GitHubAPI, "get", side_effect=failure), \
                redirect_stdout(output):
            self.assertEqual(preflight.main(["159", "--json"]), 3)
        report = json.loads(output.getvalue())
        self.assertEqual(report["task_type"], "identity-review")
        self.assertEqual((report["issue_number"], report["row"]), (159, 1))
        self.assertEqual(report["review_ref"], self.revision)
        self.assertNotIn("assessment_path", report)
        self.assertEqual(json.dumps([ISSUE, COMMENTS]), before)
        self.assertFalse((self.root / "assessments").exists())


if __name__ == "__main__":
    unittest.main()
