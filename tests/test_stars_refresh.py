"""Read local Git fixtures without checking out or publishing candidate commits."""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import check_stars_refresh as review
import github_stars as stars


class StarsRefreshTests(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(
            ["git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
             "-c", "commit.gpgsign=false", *args], cwd=self.root, text=True,
        ).strip()

    def commit(self, parent=None):
        self.git("add", "-A")
        return self.git("commit-tree", self.git("write-tree"), "-m", "fixture",
                        *(["-p", parent] if parent else []))

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q", "--object-format=sha1")
        (self.root / "data").mkdir()
        (self.root / "analytics").mkdir()
        self.catalog = self.root / "data/catalog.psv"
        self.catalog.write_text(
            "harness_id|project_name|repository\n"
            "a|A|https://github.com/x/a\nb|B|https://github.com/x/b\nc|C|https://github.com/x/c\n",
            encoding="utf-8")
        (self.root / "data/signatures.psv").write_text("harness_id|signature\nc|C\na|A\n")
        for path in review.OUTPUTS:
            (self.root / path).write_text('{"finished_at_utc":"2026-10-10T10:00:00Z"}\n')
        self.source = self.base = self.commit()
        self.snapshot = {
            "schema_version": 1, "source": stars.SOURCE, "cohort": stars.COHORT,
            "source_commit": self.source,
            "started_at_utc": "2026-10-11T03:00:00Z", "finished_at_utc": "2026-10-11T03:01:00Z",
            "records": [
                {"harness_id": "a", "project_name": "A", "repository": "https://github.com/x/a",
                 "stars": 0, "fetch_status": "ok"},
                {"harness_id": "c", "project_name": "C", "repository": "https://github.com/x/c",
                 "stars": None, "fetch_status": "not_found"},
            ],
        }

    def write(self):
        snapshot = self.snapshot
        summary = stars.summarize(snapshot)
        for path, contents in ((stars.JSON_PATH, json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n"),
                               (stars.DOC_PATH, stars.markdown(snapshot, summary)),
                               (stars.SVG_PATH, stars.svg(snapshot, summary))):
            (self.root / path).write_text(contents, encoding="utf-8")

    def check(self, candidate=None):
        if not candidate:
            self.write()
            candidate = self.commit(self.source)
        return review.check(self.root, self.base, candidate, self.source)

    def job(self):
        steps = [{"name": name, "status": "completed", "conclusion": conclusion}
                 for name, conclusion in review.JOB_STEPS.items()]
        steps[0].update(started_at="2026-10-11T03:00:00Z", completed_at="2026-10-11T03:01:00Z")
        return {
            "id": 13, "run_id": 12, "run_attempt": 2, "name": "refresh", "head_sha": self.source,
            "workflow_name": "GitHub stars snapshot", "head_branch": "main", "status": "completed",
            "html_url": "https://github.com/opensiro/vsm-harness-index/actions/runs/12/job/13",
            "conclusion": "failure", "steps": steps,
        }

    def test_job_accepts_inclusive_collection_bounds_and_rejects_another_run_on_same_source(self):
        self.write()
        head = self.commit(self.source)
        job = self.job()
        result = review.check_job(self.root, self.base, head, job)
        self.assertEqual((result["job"], result["attempt"]), (job["html_url"], 2))
        job["steps"][0].update(started_at="2026-10-12T03:00:00Z", completed_at="2026-10-12T03:01:00Z")
        with self.assertRaisesRegex(ValueError, "outside"):
            review.check_job(self.root, self.base, head, job)

    def test_cli_reports_verified_objects_only_on_success(self):
        self.write()
        head = self.commit(self.source)
        command = [sys.executable, "-B", str(SCRIPTS / "check_stars_refresh.py"),
                   "--base", self.base, "--candidate", head, "--job", "-"]
        before = self.git("status", "--short")
        for data, valid in ((json.dumps(self.job()), True), ("{}", False), ("truncated", False)):
            result = subprocess.run(command, cwd=self.root, text=True, capture_output=True, input=data)
            if valid:
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout)["candidate"], head)
            else:
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stdout, "")
                self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(self.git("status", "--short"), before)

    def test_job_rejects_wrong_repository_branch_or_attempt(self):
        job = self.job()
        for change in ({"head_branch": "other"}, {"run_attempt": True}, {"id": 10},
                       {"html_url": job["html_url"].replace("opensiro/", "another/")}):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "refresh job"):
                review.check_job(self.root, self.base, self.source, {**job, **change})

    def test_job_rejects_early_failures_missing_duplicate_or_reordered_steps(self):
        job = self.job()
        a, b, c = job["steps"]
        for steps in ([{**a, "conclusion": "failure"}, b, c], [a, {**b, "conclusion": "failure"}, c],
                      [a, b, {**c, "conclusion": "success"}], [b, a, c], [a, c], [a, b, b, c]):
            with self.subTest(steps=steps), self.assertRaisesRegex(ValueError, "failed PR step"):
                review.check_job(self.root, self.base, self.source, {**job, "steps": steps})

    def test_reads_pinned_objects_despite_later_cohort_changes_and_dirty_checkout(self):
        original = self.catalog.read_text()
        self.catalog.write_text(original.replace("x/a", "x/renamed"))
        self.base = self.commit(self.source)
        self.catalog.write_text(original)
        self.write()
        head = self.commit(self.source)
        self.catalog.write_text("uncommitted")
        result = self.check(head)
        self.assertEqual((result["included"], result["observed"], result["unavailable"]), (2, 1, ["c"]))
        self.assertEqual(self.catalog.read_text(), "uncommitted")
        self.assertEqual(result["candidate"], head)

    def test_refuses_equal_older_reversed_and_invalid_dates(self):
        for start in ("2026-10-10T10:00:00Z", "2026-10-09T00:00:00Z", "2026-10-11T03:01:01Z",
                      "2026-10-11", "2026-13-11T03:01:01Z"):
            with self.subTest(start=start), self.assertRaises(ValueError):
                self.snapshot["started_at_utc"] = start
                self.check()

    def test_refuses_analytics_updated_since_collection(self):
        (self.root / stars.DOC_PATH).write_text("new review")
        self.base = self.commit(self.source)
        with self.assertRaisesRegex(ValueError, "changed on the base"):
            self.check()

    def test_refuses_wrong_source_wrong_parent_and_symbolic_refs(self):
        self.write()
        head = self.commit(self.source)
        with self.assertRaisesRegex(ValueError, "directly"):
            self.check(self.commit(head))
        with self.assertRaisesRegex(ValueError, "full local"):
            self.check("HEAD")
        self.snapshot["source_commit"] = "b" * 40
        with self.assertRaisesRegex(ValueError, "source commit"):
            self.check()

    def test_refuses_unrelated_base(self):
        (self.root / "README.md").write_text("other root")
        self.base = self.commit()
        (self.root / "README.md").unlink()
        with self.assertRaisesRegex(ValueError, "base history"):
            self.check()

    def test_refuses_omission_reordering_or_equal_size_substitution_even_after_render(self):
        a, c = self.snapshot["records"]
        for rows in ([a], [c, a], [a, {**c, "harness_id": "b"}],
                     [{**a, "project_name": "new"}, c], [a, {**c, "repository": "https://github.com/x/b"}]):
            with self.subTest(rows=rows), self.assertRaisesRegex(ValueError, "included cohort"):
                self.snapshot["records"] = rows
                self.check()

    def test_refuses_catalog_duplicate_masking_a_missing_included_id(self):
        with self.assertRaisesRegex(ValueError, "cohort mismatch"):
            stars.included_cohort("harness_id\na\na\n", "harness_id\na\nb\n")

    def test_refuses_extra_or_missing_outputs(self):
        self.write()
        extra = self.root / "README.md"
        extra.write_text("unexpected")
        with self.assertRaisesRegex(ValueError, "three"):
            self.check(self.commit(self.source))
        extra.unlink()
        (self.root / stars.SVG_PATH).unlink()
        with self.assertRaisesRegex(ValueError, "regular"):
            self.check(self.commit(self.source))

    def test_refuses_executable_output(self):
        self.write()
        (self.root / stars.DOC_PATH).chmod(0o755)
        with self.assertRaisesRegex(ValueError, "non-executable"):
            self.check(self.commit(self.source))

    def test_refuses_drift_in_either_view(self):
        for path in [stars.DOC_PATH, stars.SVG_PATH]:
            self.write()
            (self.root / path).write_text("wrong")
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "rendered"):
                self.check(self.commit(self.source))

    def test_refuses_unobserved_or_malformed_counts(self):
        self.write()
        for value in (True, None, -1):
            record = self.snapshot["records"][0]
            record.update(stars=value, fetch_status="not_found" if value is None else "ok")
            (self.root / stars.JSON_PATH).write_text(json.dumps(self.snapshot, indent=2) + "\n")
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "star count"):
                self.check(self.commit(self.source))


if __name__ == "__main__":
    unittest.main()
