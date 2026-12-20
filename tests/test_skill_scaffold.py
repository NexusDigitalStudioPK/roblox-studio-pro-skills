from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scripts.scaffold_skill import scaffold


ROOT = Path(__file__).resolve().parents[1]


class SkillScaffoldTests(unittest.TestCase):
    def test_scaffold_creates_manifest_from_canonical_template(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            template_dir = root / "templates" / "new-skill"
            template_dir.mkdir(parents=True)
            (template_dir / "SKILL.template.md").write_text(
                (ROOT / "templates/new-skill/SKILL.template.md").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            manifest = scaffold(root, "roblox-test-specialist", "Test Specialist", "Use for test tasks.")
            text = manifest.read_text(encoding="utf-8")
            self.assertIn("name: roblox-test-specialist", text)
            self.assertIn("Use for test tasks.", text)
            self.assertIn("# Test Specialist", text)
            self.assertNotIn("replace-with-kebab-case-skill-name", text)

    def test_scaffold_rejects_bad_names_and_never_overwrites(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            template_dir = root / "templates" / "new-skill"
            template_dir.mkdir(parents=True)
            (template_dir / "SKILL.template.md").write_text(
                (ROOT / "templates/new-skill/SKILL.template.md").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                scaffold(root, "bad_slug", "Bad", "Description")
            first = scaffold(root, "roblox-safe-test", "Safe Test", "Description")
            first.write_text("preserve me", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                scaffold(root, "roblox-safe-test", "Changed", "Changed")
            self.assertEqual("preserve me", first.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
