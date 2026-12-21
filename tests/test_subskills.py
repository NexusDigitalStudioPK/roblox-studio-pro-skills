from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SubskillCatalogTests(unittest.TestCase):
    def test_catalog_matches_filesystem(self):
        catalog = json.loads((ROOT / "configs" / "subskills.json").read_text(encoding="utf-8"))
        catalog_ids = {item["id"] for item in catalog["subskills"]}

        discovered = set()
        for path in ROOT.glob("roblox-*/subskills/*/SKILL.md"):
            parent = path.parts[-4]
            sub_slug = path.parts[-2]
            discovered.add(parent + "." + sub_slug)

        self.assertEqual(catalog_ids, discovered)
        self.assertGreaterEqual(len(catalog_ids), 55)

    def test_every_subskill_has_valid_frontmatter_and_parent(self):
        catalog = json.loads((ROOT / "configs" / "subskills.json").read_text(encoding="utf-8"))
        for item in catalog["subskills"]:
            with self.subTest(subskill=item["id"]):
                path = ROOT / item["path"]
                self.assertTrue(path.is_file(), f"missing {item['path']}")
                source = path.read_text(encoding="utf-8")
                self.assertTrue(source.startswith("---\n"), f"{item['id']} missing frontmatter opener")
                self.assertIn(f"name: {item['id']}", source.split("---")[1],
                              f"{item['id']} frontmatter name mismatch")
                self.assertIn(f"parent: {item['parent']}", source.split("---")[1],
                              f"{item['id']} frontmatter parent mismatch")
                self.assertIn("## Parent skill", source,
                              f"{item['id']} missing parent skill reference")
                self.assertIn("## Closed-loop implementation loop", source,
                              f"{item['id']} missing closed-loop loop")
                self.assertIn("## Execution contract", source,
                              f"{item['id']} missing execution contract")

    def test_every_parent_skill_has_at_least_two_subskills(self):
        catalog = json.loads((ROOT / "configs" / "subskills.json").read_text(encoding="utf-8"))
        counts = {}
        for item in catalog["subskills"]:
            counts[item["parent"]] = counts.get(item["parent"], 0) + 1
        skill_catalog = json.loads((ROOT / "configs" / "skill-catalog.json").read_text(encoding="utf-8"))
        for record in skill_catalog["skills"]:
            slug = record["slug"]
            self.assertIn(slug, counts, f"{slug} has no subskills")
            self.assertGreaterEqual(counts[slug], 2, f"{slug} has fewer than 2 subskills")


if __name__ == "__main__":
    unittest.main()
