"""Local boundary tests. No Codex, network, or existing project writes."""

import argparse
import json
import os
from contextlib import chdir, redirect_stdout
from io import StringIO
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import call, patch

import install
import pilot_label
import pilot_labels
import policy

CI = runpy.run_path(str(install.SOURCE / "ci.py"))


class LabelTests(unittest.TestCase):
    def test_format_label(self):
        self.assertEqual(pilot_label.format_label("  New  York\t"), "NEW  YORK")
        self.assertEqual(pilot_label.format_label(""), "")
        self.assertEqual(pilot_label.format_label("   "), "")

    def test_format_labels(self):
        for values, expected in [([" b ", "", "a", "b"], ["B", "", "A", "B"]), ([], [])]:
            with self.subTest(values=values):
                original = values.copy()
                result = pilot_labels.format_labels(values)
                self.assertEqual(result, expected)
                self.assertIsNot(result, values)
                self.assertEqual(values, original)

    def test_count_nonempty_labels(self):
        for values, expected in [
            ([], 0),
            (["", " ", "\t"], 0),
            ([" a ", " ", "A"], 2),
            (["a", "a"], 2),
            ([" ", "x"], 1),
        ]:
            with self.subTest(values=values):
                original = values.copy()
                result = pilot_labels.count_nonempty_labels(values)
                self.assertIs(type(result), int)
                self.assertEqual(result, expected)
                self.assertEqual(values, original)

    def test_count_uses_each_formatter_result(self):
        with patch.object(pilot_label, "format_label", side_effect=["", "B", ""]) as formatter:
            self.assertEqual(pilot_labels.count_nonempty_labels([" a ", "b", " a "]), 1)
            self.assertEqual(formatter.call_args_list, [call(" a "), call("b"), call(" a ")])

    def test_has_nonempty_labels(self):
        for values, expected in [
            ([], False),
            (["", " ", "\t"], False),
            ([" a ", " ", "A"], True),
            (["a", "a"], True),
            ([" ", "x"], True),
        ]:
            with self.subTest(values=values):
                original = values.copy()
                with patch.object(
                    pilot_labels, "count_nonempty_labels", wraps=pilot_labels.count_nonempty_labels
                ) as count:
                    self.assertIs(pilot_labels.has_nonempty_labels(values), expected)
                count.assert_called_once_with(values)
                self.assertIs(count.call_args.args[0], values)
                self.assertEqual(values, original)

    def test_presence_follows_count_result(self):
        for values, result, expected in [(["a"], 0, False), ([" "], 1, True)]:
            with self.subTest(values=values):
                with patch.object(pilot_labels, "count_nonempty_labels", return_value=result):
                    self.assertIs(pilot_labels.has_nonempty_labels(values), expected)


class PackageTests(unittest.TestCase):
    def test_round_trip_preserves_other_hooks_and_refuses_drift(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(install, "check_runtime"):
            root = Path(tmp)
            hooks = root / "custom-codex-home/hooks.json"
            hooks.parent.mkdir()
            existing = {"hooks": {"SessionStart": [{"matcher": "clear", "hooks": []}], "Stop": []}}
            hooks.write_text(json.dumps(existing))
            install.install(root, hooks.parent)
            once = hooks.read_bytes()
            install.install(root, hooks.parent)
            self.assertEqual(hooks.read_bytes(), once)
            skill = root / ".agents/skills/bmad-delivery/SKILL.md"
            original = skill.read_bytes()
            skill.write_text("local edits")
            with self.assertRaises(ValueError):
                install.install(root, hooks.parent, remove=True)
            self.assertEqual(skill.read_text(), "local edits")
            skill.write_bytes(original)
            hooks.write_text(json.dumps(existing))
            with self.assertRaises(ValueError):
                install.install(root, hooks.parent)
            hooks.write_bytes(once)
            install.install(root, hooks.parent, remove=True)
            install.install(root, hooks.parent, remove=True)
            self.assertEqual(json.loads(hooks.read_text()), existing)
            self.assertFalse(skill.exists())

    def test_session_start_respects_nested_checkouts_and_partial_setups(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("config.toml", "scripts/render_skill.py", "method/scripts/tickets.py"):
                file = root / "_bmad" / name
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text("[core]\n" if name.endswith("toml") else "")
            for name in ("method", "core-tools"):
                record = root / f".agents/skills/bmod-{name}/bmod.toml"
                record.parent.mkdir(parents=True)
                record.write_text('[bmod]\nversion="7.3.0"\n')
            nested = root / "nested"
            nested.mkdir()

            def reminder():
                return subprocess.check_output(
                    [sys.executable, "-I", "-B", install.SOURCE / "session_start.py"],
                    input=json.dumps({"cwd": str(nested)}), text=True)

            self.assertIn("$bmad-delivery", reminder())
            (nested / ".git").touch()
            self.assertEqual(reminder(), "")
            (nested / ".git").unlink()
            (nested / "_bmad").mkdir()
            self.assertEqual(reminder(), "")

    def test_ci_requires_one_success_from_expected_producer_on_reviewed_commit(self):
        sha = "a" * 40
        check = dict(head_sha=sha, name="unit", app={"id": 2}, status="completed",
                     conclusion="success", html_url="fixture")
        verify = CI["verify_runs"]
        verify({"unit": 2}, sha, [check])
        for runs in ([], [check, check], [dict(check, conclusion="skipped")],
                     [dict(check, status="in_progress", conclusion=None)],
                     [dict(check, conclusion="failure")],
                     [dict(check, head_sha="b" * 40)], [dict(check, app={"id": 1})]):
            with self.subTest(runs=runs), self.assertRaises(ValueError):
                verify({"unit": 2}, sha, runs)


class PolicyTests(unittest.TestCase):
    def test_approval_preserves_settings_and_binds_paginated_producers(self):
        sha = "a" * 40
        jobs = [dict(id=app, name=name, head_sha=sha, app={"id": app}, status="completed",
                     conclusion="success", html_url="fixture") for name, app in
                (("workflow", 1), ("protected", 2), ("rules", 3), ("saved", 4))]
        protection = {"contexts": ["protected"], "checks": [{"context": "protected", "app_id": 2}]}
        rules = [[{"type": "required_status_checks", "parameters": {
            "required_status_checks": [{"context": "rules", "integration_id": 3}]}}]]
        pages = [dict(total_count=4, check_runs=jobs[:2]), dict(total_count=4, check_runs=jobs[2:])]
        expected = {"workflow": 1, "protected": 2, "rules": 3, "saved": 4}
        with tempfile.TemporaryDirectory() as tmp, chdir(tmp), patch.object(policy, "target", return_value={}) as target, \
                patch.object(policy, "metadata", return_value=(protection, rules, [])), \
                patch.object(policy, "runs", return_value=pages):
            path = Path(".bmad-delivery.toml")
            original = 'repository="owner/repo"\nbase="main"\n[required]\nsaved=4\n[custom]\nkeep=true\n'
            args = ["owner/repo", "main", sha, "--job", "workflow"]
            for invalid in (original.replace("main", "bad branch"), original.replace("owner/repo", "owner/..")):
                with self.subTest(invalid=invalid):
                    path.write_bytes(invalid.encode())
                    with self.assertRaises(ValueError):
                        policy.prepare(args)
                    target.assert_not_called()
                    self.assertEqual(path.read_bytes(), invalid.encode())
            path.write_text(original)
            proposal = policy.prepare(args)
            self.assertEqual(proposal["required"], expected)
            self.assertEqual(path.read_text(), original)
            candidate = Path("draft")
            candidate.write_text(original.replace("saved=4", "saved=4\nworkflow=1\nprotected=2\nrules=3"))
            apply = args + ["--approve", proposal["approval"], "--candidate", str(candidate)]
            path.write_text(original + "# changed\n")
            with self.assertRaises(ValueError):
                policy.prepare(apply)
            self.assertTrue(path.read_text().endswith("# changed\n"))
            path.write_text(original)
            policy.prepare(apply)
            self.assertEqual(CI["config"](), dict(repository="owner/repo", base="main",
                                                  required=expected, custom={"keep": True}))
            ready = dict(state="OPEN", isDraft=False, headRefOid=sha, baseRefName="main")
            observe = CI["observe"]
            request = argparse.Namespace(pr=1, sha=sha)
            with patch.dict(observe.__globals__, read=lambda *a: pages if a[0] == "api" else ready):
                for pr in (1, None):
                    with self.subTest(pr=pr), redirect_stdout(StringIO()) as output:
                        observe(argparse.Namespace(pr=pr, sha=sha))
                        self.assertIn(f"CI verified for {sha} — this check grants no merge or release authority",
                                      output.getvalue())
            for changed in (dict(ready, isDraft=True), dict(ready, headRefOid="b" * 40)):
                responses = iter([ready, pages, changed])
                with patch.dict(observe.__globals__, read=lambda *a: next(responses)), self.assertRaises(ValueError):
                    observe(request)
            missing = jobs[1:]
            ambiguous = jobs + [dict(jobs[0], id=5, app={"id": 9})]
            invalid = [dict(jobs[0], app={"id": True}), *jobs[1:]]
            for bad in ([], pages[:1], [dict(total_count=3, check_runs=missing)],
                        [dict(total_count=5, check_runs=ambiguous)],
                        [dict(total_count=4, check_runs=invalid)]):
                with self.subTest(bad=bad), patch.object(policy, "runs", return_value=bad), \
                        self.assertRaises(ValueError):
                    policy.prepare(args)

    def test_unavailable_metadata_needs_decision_and_changed_target_invalidates_it(self):
        sha = "a" * 40
        check = {"id": 1, "name": "unit", "head_sha": sha, "app": {"id": 9}}
        args = ["owner/repo", "main", sha, "--job", "unit"]
        with tempfile.TemporaryDirectory() as tmp, chdir(tmp), \
                patch.object(policy, "target", return_value={"base_sha": sha}) as target, \
                patch.object(policy, "api", side_effect=[
                    subprocess.CalledProcessError(1, "gh", stderr="HTTP 403"), [[]]] * 3), \
                patch.object(policy, "runs", return_value=[dict(total_count=1, check_runs=[check])]):
            path = Path(".bmad-delivery.toml")
            proposed = policy.prepare(args)
            self.assertEqual(proposed["unavailable"], ["protection unavailable (403)"])
            self.assertFalse(path.exists())
            approved = args + ["--approve", proposed["approval"]]
            target.return_value = {"base_sha": "b" * 40}
            with self.assertRaises(ValueError):
                policy.prepare(approved)
            self.assertFalse(path.exists())
            target.return_value = {"base_sha": sha}
            policy.prepare(approved)
            self.assertEqual(CI["config"]()["required"], {"unit": 9})
            os.link(path, "linked")
            with self.assertRaises(ValueError):
                policy.prepare(approved)
