"""Harness regression tests only; these are not application tests."""
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch
from subprocess import CompletedProcess
from check_repository import ROOT, REQUIRED_CHECKS, REQUIRED_PATHS, check_structure, load_config, validate_config
from run_quality import execute

class QualityHarnessTests(unittest.TestCase):
    def setUp(self):
        self.cfg = load_config(ROOT)
        # Tests must work after actual project mode is activated.
        self.cfg["mode"] = "template"
        self.cfg["approval_reference"] = ""
        self.cfg["additional_checks"] = {}
        for check in self.cfg["checks"].values():
            check.update(commands=[], not_applicable=False, reason="", approval_reference="")
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo"
        for relative in REQUIRED_PATHS:
            target = self.root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / relative, target)
        for folder in ("06_ソースコード", "07_テストコード"):
            (self.root / folder).mkdir()
            (self.root / folder / "README.md").write_text("stub", encoding="utf-8")
        self.save()

    def save(self):
        (self.root / "04_設定/quality.json").write_text(json.dumps(self.cfg), encoding="utf-8")

    def activate(self):
        self.cfg["mode"] = "active"
        self.cfg["approval_reference"] = "TEST-FIXTURE ONLY"
        for name in REQUIRED_CHECKS:
            self.cfg["checks"][name]["commands"] = [ [sys.executable, "-c", "print('fixture')"] ]
        self.save()

    def test_template_not_release(self):
        self.assertEqual(validate_config(self.cfg), [])
        self.assertEqual(execute(self.root), 2)
        self.assertEqual(execute(self.root, ci=True), 0)

    def test_template_source_rejected(self):
        (self.root / "06_ソースコード/app.txt").write_text("fixture", encoding="utf-8")
        self.assertTrue(check_structure(self.root))

    def test_template_test_file_rejected(self):
        (self.root / "07_テストコード/example_test.py").write_text("fixture", encoding="utf-8")
        self.assertTrue(check_structure(self.root))

    def test_checks_run_from_one_validated_snapshot(self):
        self.activate()
        with patch("json.loads", return_value=self.cfg) as read, \
                patch("run_quality.subprocess.run", return_value=CompletedProcess([], 0)) as command:
            self.assertEqual(execute(self.root, ci=True), 0)
            read.assert_called_once()
            self.assertEqual(command.call_count, len(REQUIRED_CHECKS))

    def test_template_checks_all_locations(self):
        for name in ("src/app.py", "tests/test_sample.py", "client/package.json",
                     "MyApp.sln", "nested/CMakeLists.txt", "Dockerfile", "05_スクリプト/other.py"):
            with self.subTest(name=name):
                target = self.root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("fixture", encoding="utf-8")
                try:
                    self.assertEqual(execute(self.root, ci=True), 1)
                finally:
                    target.unlink()

    def test_template_accepts_documentation(self):
        (self.root / "memo.md").write_text("draft", encoding="utf-8")
        self.assertEqual(execute(self.root, ci=True), 0)

    def test_active_accepts_other_layout_and_runs_checks(self):
        self.activate()
        (self.root / "src").mkdir()
        (self.root / "src/app.py").write_text("fixture", encoding="utf-8")
        with patch("run_quality.subprocess.run", return_value=CompletedProcess([], 0)) as mock:
            self.assertEqual(execute(self.root, ci=True), 0)
            self.assertEqual(mock.call_count, len(REQUIRED_CHECKS))

    def test_active_empty_rejected(self):
        self.cfg["mode"] = "active"
        self.save()
        self.assertTrue(validate_config(self.cfg))
        self.assertEqual(execute(self.root, ci=True), 1)

    def test_active_check_pass(self):
        self.activate()
        with patch("run_quality.subprocess.run", return_value=CompletedProcess([], 0)) as mock:
            self.assertEqual(execute(self.root, ci=True), 0)
            self.assertEqual(mock.call_count, len(REQUIRED_CHECKS))

    def test_active_check_failure(self):
        self.activate()
        returns = [CompletedProcess([], 0), CompletedProcess([], 1)] + [CompletedProcess([], 0)] * (len(REQUIRED_CHECKS)-2)
        with patch("run_quality.subprocess.run", side_effect=returns):
            self.assertEqual(execute(self.root, ci=True), 1)

    def test_required_scan_not_waivable(self):
        self.activate()
        self.cfg["checks"]["sast"].update(commands=[], not_applicable=True, reason="fixture", approval_reference="fixture")
        self.assertTrue(validate_config(self.cfg))

    def test_setup_fail_blocks(self):
        self.activate()
        with patch("run_quality.subprocess.run", return_value=CompletedProcess([], 1)) as mock:
            self.assertEqual(execute(self.root, ci=True), 1)
            self.assertEqual(mock.call_count, 1)

if __name__ == "__main__":
    unittest.main()
