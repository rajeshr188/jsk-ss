"""Stdlib-only infrastructure tests also run in the cheap scope job."""
from pathlib import Path
import io
import os
from tempfile import TemporaryDirectory
import subprocess
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from django_project.ci_scope import (changed_paths, main, prose_path, require_publication,
    require_validation, validate_prose, validation_mode)


class CiScopeTests(unittest.TestCase):
    def publication(self, **changes):
        return require_publication(**(dict(scope_result='success', mode='full',
            validation_result='success', publication_result='success', event='push',
            ref='refs/heads/main', publish_requested=False) | changes))

    def test_runtime_main_cannot_pass_without_image_even_after_successful_reuse(self):
        self.assertIn('build, scan and publication passed', self.publication())
        for result in ['skipped', 'failure', 'cancelled', 'queued', '', None]:
            with self.subTest(result=result), self.assertRaises(ValueError):
                self.publication(publication_result=result)

    def test_publication_never_overrides_failed_validation_or_an_unknown_context(self):
        for changes in [{'scope_result': result} for result in ['skipped', 'failure', 'cancelled']] + [
                {'validation_result': result} for result in ['skipped', 'failure', 'cancelled']] + [
                {'mode': 'unknown'}, {'ref': 'refs/pull/85/merge'}, {'event': 'pull_request'},
                {'publish_requested': 'true'}]:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.publication(**changes)

    def test_docs_and_manual_validation_do_not_claim_or_publish_a_release(self):
        for changes in [dict(mode='docs'), dict(event='workflow_dispatch')]:
            self.assertIn('no production image', self.publication(publication_result='skipped', **changes))
            with self.assertRaises(ValueError): self.publication(**changes)
        self.assertIn('publication passed', self.publication(event='workflow_dispatch', publish_requested=True))
        with self.assertRaises(ValueError):
            self.publication(event='workflow_dispatch', publish_requested=True, publication_result='skipped')

    def test_actual_publication_command_refuses_the_observed_skipped_image(self):
        env=dict(SCOPE_RESULT='success', VALIDATION_MODE='full', VALIDATION_RESULT='success',
            PUBLICATION_RESULT='skipped', GITHUB_EVENT_NAME='push', GITHUB_REF='refs/heads/main')
        with patch.dict(os.environ, env, clear=True), patch('sys.argv', ['ci_scope', 'publication']):
            with self.assertRaises(ValueError): main()
            with patch.dict(os.environ, PUBLICATION_RESULT='success'), patch('sys.stdout', new_callable=io.StringIO) as output:
                main()
                self.assertIn('publication passed', output.getvalue())

    def test_prose_changes_have_an_explicit_lightweight_path(self):
        for event in ("push", "pull_request"):
            self.assertEqual(validation_mode(["docs/STATUS.md", "README.md", "CONTRIBUTING.md"], event=event), "docs")
        self.assertEqual(validation_mode(["docs/decisions/ADR-0017.md"], event="pull_request"), "docs")

    def test_runtime_handbook_assets_build_financial_and_unknown_paths_need_every_test(self):
        for name in ("docs/guides/plan-configuration/index.html", "docs/guides/plan-configuration/assets/a.jpg",
                     "docs/guides/plan-configuration/source.md",
                     "schemes/services.py", "accounts/models.py", "templates/home.html", "Dockerfile",
                     ".github/workflows/ci.yml", "django_project/ci_scope.py", "uv.lock",
                     "compose.production.yml", "compose.single-host.yml", "deploy/postgres/Dockerfile",
                     "deploy/single_host.py", ".dockerignore", "new-unknown-file", "../docs/STATUS.md", "/docs/a.md"):
            with self.subTest(name=name):
                self.assertEqual(validation_mode(["docs/STATUS.md", name], event="pull_request"), "full")
        self.assertEqual(validation_mode([], event="push"), "full")
        self.assertEqual(validation_mode(["docs/STATUS.md"], event="workflow_dispatch"), "full")
        with self.assertRaises(ValueError): validation_mode([], event="unknown")

    def test_paths_are_nul_delimited_no_shell_and_rename_deletions_cannot_hide_code(self):
        with patch('subprocess.run',return_value=SimpleNamespace(returncode=0)), \
                patch("subprocess.check_output", return_value=b"schemes/old.py\0docs/new.md\0") as diff:
            names = changed_paths("base-ref", "head-ref")
        self.assertEqual(names, ["schemes/old.py", "docs/new.md"])
        self.assertIn("--no-renames", diff.call_args.args[0])
        self.assertEqual(validation_mode(names, event="pull_request"), "full")
        with patch("subprocess.check_output") as diff:
            self.assertEqual(changed_paths("0" * 40, "head"), [])
            diff.assert_not_called()
        with patch('subprocess.run',return_value=SimpleNamespace(returncode=128)), \
                patch('subprocess.check_output') as diff:
            self.assertEqual(changed_paths('unavailable-shallow-base','head'),[])
            diff.assert_not_called()

    def test_deleted_or_utf8_prose_is_valid_but_binary_and_runtime_paths_are_not(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "README.md").write_text("Readable documentation", encoding="utf-8")
            validate_prose(root, ["README.md", "docs/deleted.md"])
            (root / "README.md").write_bytes(b"bad\x00text")
            with self.assertRaises(ValueError): validate_prose(root, ["README.md"])
            with self.assertRaises(ValueError): validate_prose(root, ["Dockerfile"])

    def test_required_gate_never_accepts_missing_scope_or_failed_incomplete_runtime_tests(self):
        self.assertIn("Documentation-only", require_validation(scope_result="success", mode="docs",
            checks_result="skipped", tests_result="skipped"))
        self.assertIn("Full application", require_validation(scope_result="success", mode="full",
            checks_result="success", tests_result="success"))
        for changes in ({"scope_result": "failure"}, {"scope_result": "skipped"},
                        {"tests_result": "failure"}, {"tests_result": "cancelled"},
                        {"tests_result": "skipped"}, {"checks_result": "skipped"}, {"mode": "unknown"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                require_validation(**(dict(scope_result="success", mode="full",
                    checks_result="success", tests_result="success") | changes))

    def test_actual_git_diff_recognises_prose_and_does_not_hide_runtime_renames(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            def git(*args):
                return subprocess.check_output(["git", *args], cwd=root, stderr=subprocess.DEVNULL).decode().strip()
            git("init")
            git("config", "user.name", "Synthetic CI scope test")
            git("config", "user.email", "scope@example.invalid")
            (root / "README.md").write_text("Initial prose\n")
            (root / "Dockerfile").write_text("FROM scratch\n")
            git("add", "."); git("commit", "-m", "Synthetic base")
            base = git("rev-parse", "HEAD")
            (root / "README.md").write_text("Updated prose\n")
            git("add", "."); git("commit", "-m", "Synthetic docs")
            docs = git("rev-parse", "HEAD")
            self.assertEqual(validation_mode(changed_paths(base, docs, cwd=root), event="pull_request"), "docs")
            (root / "docs").mkdir()
            git("mv", "Dockerfile", "docs/former.md")
            git("commit", "-m", "Synthetic code rename")
            head = git("rev-parse", "HEAD")
            self.assertEqual(validation_mode(changed_paths(docs, head, cwd=root), event="push"), "full")


if __name__ == "__main__":
    unittest.main()
