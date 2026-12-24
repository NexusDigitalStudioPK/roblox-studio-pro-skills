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
        self.assertGreaterEqual(len(catalog_ids), 70)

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
    """Fail when a merged subskill section is missing required fields."""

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
                    has_focus = "**Focus:**" in body
                    has_when = "**When to load:**" in body
                    self.assertTrue(has_focus,
                                    f"{parent_sk.parent.name}:{title} missing Focus")
                    self.assertTrue(has_when,
                                    f"{parent_sk.parent.name}:{title} missing When to load")

    def test_all_subskill_sections_have_real_technique_content(self):
        """Each subskill section must have Architecture or Test matrix content."""
        for parent_sk in ROOT.glob("roblox-*/SKILL.md"):
            source = parent_sk.read_text(encoding="utf-8")
            sections = self._subskill_sections(source)
            for title, body in sections.items():
                with self.subTest(skill=parent_sk.parent.name, subskill=title):
                    has_substance = (
                        "## Architecture" in body or
                        "## Test matrix" in body
                    )
                    self.assertTrue(has_substance,
                                    f"{parent_sk.parent.name}:{title} section has no technique content")


class SkillFilePresenceTests(unittest.TestCase):
    """Fail when a skill lists an inline-code file path that is missing from its own folder."""

    _PATH_LIKE = re.compile(r"`([^`\n]+)`")
    _MD_LINK = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
    _EXTENSIONS = (".luau", ".md", ".json", ".py", ".csv", ".toml", ".yml", ".yaml", ".sh", ".txt")

    def _listed_skill_files(self, source):
        """Return skill-local file paths listed in inline code or markdown links."""
        listed = []
        for span in self._PATH_LIKE.findall(source):
            candidate = span.strip()
            if not candidate.endswith(self._EXTENSIONS):
                continue
            if " " in candidate:
                continue
            if candidate.startswith(("http", "#", "../", "./", "/")):
                continue
            if any(ch in candidate for ch in ("<", ">", "{", "}", "*", "$", "|", "%")):
                continue
            # Skill-local assets under assets/ must exist in the skill folder.
            # scripts/ and references/ may resolve to the skill folder or the repo root
            # (shared templates), so those are checked against both locations.
            if candidate.startswith("assets/"):
                listed.append((candidate, "skill"))
            elif candidate.startswith(("scripts/", "references/")):
                listed.append((candidate, "either"))
        for _text, url in self._MD_LINK.findall(source):
            candidate = url.strip()
            if not candidate.endswith(self._EXTENSIONS):
                continue
            if " " in candidate:
                continue
            if candidate.startswith(("http", "#", "../", "./", "/")):
                continue
            if any(ch in candidate for ch in ("<", ">", "{", "}", "*", "$", "|", "%")):
                continue
            if candidate.startswith("assets/"):
                listed.append((candidate, "skill"))
            elif candidate.startswith(("scripts/", "references/")):
                listed.append((candidate, "either"))
        return listed

    def test_files_listed_in_skill_exist_in_skill_folder(self):
        for parent_sk in ROOT.glob("roblox-*/SKILL.md"):
            skill_dir = parent_sk.parent
            source = parent_sk.read_text(encoding="utf-8")
            missing = []
            for rel, mode in self._listed_skill_files(source):
                in_skill = (skill_dir / rel).is_file()
                in_root = (ROOT / rel).is_file()
                if mode == "skill" and not in_skill:
                    missing.append(rel)
                elif mode == "either" and not in_skill and not in_root:
                    missing.append(rel)
            self.assertEqual(
                missing, [],
                f"{parent_sk.parent.name}: files listed but missing from skill folder (or repo root): {missing}",
            )


if __name__ == "__main__":
    unittest.main()
