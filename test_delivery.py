"""Local boundary tests. No Codex, network, or existing project writes."""

import json
import runpy
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import install

CI = runpy.run_path(str(install.SOURCE / "ci.py"))


class PackageTests(unittest.TestCase):
    def test_round_trip_preserves_other_hooks_and_refuses_drift(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(install, "check_runtime"):
            root = Path(tmp)
            hooks = root / ".codex/hooks.json"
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

    def test_ci_requires_one_success_from_expected_producer_on_reviewed_commit(self):
        sha = "a" * 40
        check = dict(head_sha=sha, name="unit", app={"id": 2}, status="completed",
                     conclusion="success", html_url="fixture")
        verify = CI["verify_runs"]
        verify({"unit": 2}, sha, [check])
        for runs in ([], [check, check], [dict(check, conclusion="skipped")],
                     [dict(check, head_sha="b" * 40)], [dict(check, app={"id": 1})]):
            with self.subTest(runs=runs), self.assertRaises(ValueError):
                verify({"unit": 2}, sha, runs)
