from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SubskillCatalogTests(unittest.TestCase):
    def test_catalog_ids_are_unique(self):
        catalog = json.loads((ROOT / "configs" / "subskills.json").read_text(encoding="utf-8"))
        catalog_ids = [item["id"] for item in catalog["subskills"]]
        self.assertEqual(len(catalog_ids), len(set(catalog_ids)))
        self.assertGreaterEqual(len(catalog_ids), 55)

    def test_every_parent_has_two_subskill_sections(self):
        catalog = json.loads((ROOT / "configs" / "subskills.json").read_text(encoding="utf-8"))
        expected = {}
        for item in catalog["subskills"]:
            expected[item["parent"]] = expected.get(item["parent"], 0) + 1
        for slug, expected_count in expected.items():
            parent_sk = ROOT / slug / "SKILL.md"
            self.assertTrue(parent_sk.is_file(), f"missing {slug}/SKILL.md")
            source = parent_sk.read_text(encoding="utf-8")
            count = len(re.findall(r"\n## Subskill: ", source))
            self.assertEqual(count, expected_count,
                             f"{slug}: expected {expected_count} subskill sections, found {count}")


class SubskillCompletenessTests(unittest.TestCase):
    """Fail when a merged subskill section is incomplete."""

    def _subskill_sections(self, source):
        sections = {}
        parts = re.split(r"\n## Subskill: ", source)
        for part in parts[1:]:
            newline = part.find("\n")
            if newline == -1:
                title = part.strip()
                body = ""
            else:
                title = part[:newline].strip()
                body = part[newline + 1:].strip()
            sections[title] = body
        return sections

    def test_all_subskill_sections_have_focus_and_when_to_load(self):
        for parent_sk in ROOT.glob("roblox-*/SKILL.md"):
            source = parent_sk.read_text(encoding="utf-8")
            sections = self._subskill_sections(source)
            for title, body in sections.items():
                with self.subTest(skill=parent_sk.parent.name, subskill=title):
                    has_focus = "**Focus:**" in body or "## Mission" in body
                    has_when = "**When to load:**" in body or "## When to load" in body
                    self.assertTrue(has_focus,
                                    f"{parent_sk.parent.name}:{title} missing Focus/Mission")
                    self.assertTrue(has_when,
                                    f"{parent_sk.parent.name}:{title} missing When to load")

    def test_all_subskill_sections_have_real_technique_content(self):
        """Each subskill section must have more than a title and one-line focus."""
        for parent_sk in ROOT.glob("roblox-*/SKILL.md"):
            source = parent_sk.read_text(encoding="utf-8")
            sections = self._subskill_sections(source)
            for title, body in sections.items():
                with self.subTest(skill=parent_sk.parent.name, subskill=title):
                    has_substance = (
                        "###" in body or
                        "| Test |" in body or
                        len(body.split("\n")) > 6
                    )
                    self.assertTrue(has_substance,
                                    f"{parent_sk.parent.name}:{title} section is incomplete")


if __name__ == "__main__":
    unittest.main()
