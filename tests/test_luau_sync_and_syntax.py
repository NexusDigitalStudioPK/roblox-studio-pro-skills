from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class LuauDriftTests(unittest.TestCase):
    """Regression tests: duplicated helper scripts must stay in sync."""

    def test_vfx_service_copies_match(self):
        copies = [
            ROOT / "scripts" / "VFXService.luau",
            ROOT / "roblox-custom-vfx" / "assets" / "VFXService.luau",
        ]
        existing = [p for p in copies if p.is_file()]
        self.assertGreaterEqual(len(existing), 1, "VFXService.luau canonical copy missing")
        if len(existing) >= 2:
            contents = [p.read_text(encoding="utf-8") for p in existing]
            for c in contents:
                self.assertEqual(c, contents[0], "VFXService.luau copies have drifted")

    def test_vfx_controller_copies_match(self):
        copies = [
            ROOT / "scripts" / "VFXController.luau",
            ROOT / "roblox-custom-vfx" / "assets" / "VFXController.luau",
        ]
        existing = [p for p in copies if p.is_file()]
        self.assertGreaterEqual(len(existing), 1, "VFXController.luau canonical copy missing")
        if len(existing) >= 2:
            contents = [p.read_text(encoding="utf-8") for p in existing]
            for c in contents:
                self.assertEqual(c, contents[0], "VFXController.luau copies have drifted")

    def test_verify_model_copies_match(self):
        copies = [
            ROOT / "scripts" / "verify_model.luau",
            ROOT / "roblox-detailed-modeling" / "assets" / "verify_model.luau",
        ]
        existing = [p for p in copies if p.is_file()]
        self.assertGreaterEqual(len(existing), 1, "verify_model.luau canonical copy missing")
        if len(existing) >= 2:
            contents = [p.read_text(encoding="utf-8") for p in existing]
            for c in contents:
                self.assertEqual(c, contents[0], "verify_model.luau copies have drifted")


class LuauSyntaxSanityTests(unittest.TestCase):
    """Lightweight Luau syntax sanity checks (repository validation only).

    These catch obvious syntax drift. They do not prove the Luau runs in Studio;
    Studio playtests are required for that and are marked NOT RUN unless evidence
    exists.
    """

    def _luau_files(self):
        return sorted(ROOT.rglob("*.luau"))

    def test_no_tabs_in_luau(self):
        for path in self._luau_files():
            with self.subTest(file=str(path.relative_to(ROOT))):
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("\t", text, f"{path} uses tabs; use spaces")

    def test_balanced_parens_and_brackets(self):
        pairs = {"(": ")", "[": "]", "{": "}"}
        openers = set(pairs)
        closers = set(pairs.values())
        for path in self._luau_files():
            with self.subTest(file=str(path.relative_to(ROOT))):
                text = path.read_text(encoding="utf-8")
                # Strip strings and comments crudely to avoid false positives.
                text = re.sub(r"--\[\[.*?\]\]", "", text, flags=re.S)
                text = re.sub(r"--[^\n]*", "", text)
                text = re.sub(r'\"(?:\\.|[^\"\\])*\"', '""', text)
                text = re.sub(r"\'(?:\\.|[^\'\\])*\'", "''", text)
                stack = []
                for ch in text:
                    if ch in openers:
                        stack.append(ch)
                    elif ch in closers:
                        if not stack or pairs[stack.pop()] != ch:
                            self.fail(f"{path}: unbalanced brackets/parens")
                self.assertFalse(stack, f"{path}: unclosed brackets/parens {stack}")

    def test_audit_only_is_read_only(self):
        """audit_only.luau must never apply changes (documents the read-only contract)."""
        path = ROOT / "scripts" / "audit_only.luau"
        self.assertTrue(path.is_file(), "audit_only.luau must exist")
        text = path.read_text(encoding="utf-8")
        self.assertIn("No instances or properties were changed", text)
        self.assertNotIn(":Destroy()", text)
        self.assertNotIn(".Parent =", text)


if __name__ == "__main__":
    unittest.main()
