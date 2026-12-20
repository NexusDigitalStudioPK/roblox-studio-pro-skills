from __future__ import annotations
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("subset_builder", ROOT / "scripts" / "build_skill_subset.py")
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class SkillSubsetBuilderTests(unittest.TestCase):
    def setUp(self):
        self.catalog, self.packs = MODULE.load_registry()

    def test_catalog_count_matches_quality_standards_and_is_unique(self):
        names = [item["slug"] for item in self.catalog["skills"]]
        standards = json.loads((ROOT / "configs" / "quality-standards.json").read_text(encoding="utf-8"))
        self.assertEqual(standards["target_skill_count"], len(names))
        self.assertEqual(len(names), len(set(names)))

    def test_new_specialist_packs_resolve_their_dependencies(self):
        expected = {
            "npc-ai-and-navigation": {"roblox-npc-ai-engineer", "roblox-gameplay-systems", "roblox-networking-engineer", "roblox-security-engineer"},
            "procedural-content-production": {"roblox-procedural-content-engineer", "roblox-terrain-builder", "roblox-level-design-specialist"},
            "camera-and-controls": {"roblox-camera-systems-engineer", "roblox-input-accessibility-engineer"},
            "vehicles-and-physics": {"roblox-vehicle-systems-engineer", "roblox-gameplay-systems", "roblox-networking-engineer", "roblox-security-engineer", "roblox-input-accessibility-engineer"},
            "player-communication-safety": {"roblox-player-communication-safety-engineer", "roblox-social-systems-engineer", "roblox-security-engineer", "roblox-localization-specialist", "roblox-automated-qa"},
        }
        for pack_id, required in expected.items():
            with self.subTest(pack=pack_id):
                names = set(MODULE.resolve_skill_set(self.catalog, self.packs, pack_id))
                self.assertTrue(required.issubset(names))
                self.assertTrue(set(self.packs["baseline_skills"]).issubset(names))

    def test_pack_includes_baseline_and_recursive_dependencies(self):
        names = set(MODULE.resolve_skill_set(self.catalog, self.packs, "combat-and-abilities"))
        self.assertTrue(set(self.packs["baseline_skills"]).issubset(names))
        self.assertIn("roblox-combat-systems-engineer", names)
        self.assertIn("roblox-character-abilities", names)
        self.assertIn("roblox-security-engineer", names)

    def test_custom_subset_includes_core_and_dependencies(self):
        names = set(MODULE.resolve_skill_set(self.catalog, self.packs, requested=["roblox-terrain-builder"]))
        self.assertIn("roblox-terrain-builder", names)
        self.assertIn("roblox-world-architect", names)
        self.assertTrue(set(self.packs["baseline_skills"]).issubset(names))

    def test_unknown_pack_and_skill_are_rejected(self):
        with self.assertRaises(ValueError):
            MODULE.resolve_skill_set(self.catalog, self.packs, "bad-pack")
        with self.assertRaises(ValueError):
            MODULE.resolve_skill_set(self.catalog, self.packs, requested=["bad-skill"])

    def test_output_path_cannot_overwrite_repository_sources(self):
        with self.assertRaises(ValueError):
            MODULE.build_subset(ROOT, ["roblox-terrain-builder"], ROOT / "configs", self.catalog, self.packs)

    def test_existing_output_requires_force(self):
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / "subset"
            destination.mkdir()
            with self.assertRaises(FileExistsError):
                MODULE.build_subset(ROOT, ["roblox-terrain-builder"], destination, self.catalog, self.packs)

    def test_subset_is_self_contained_filtered_and_zip_ready(self):
        names = MODULE.resolve_skill_set(self.catalog, self.packs, requested=["roblox-terrain-builder"])
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / "subset"
            MODULE.build_subset(ROOT, names, destination, self.catalog, self.packs, "test-pack", True)
            found = {path.parent.name for path in destination.glob("roblox-*/SKILL.md")}
            self.assertEqual(set(names), found)
            self.assertTrue((destination / "AGENT_EXECUTION_CONTRACT.md").is_file())
            self.assertTrue((destination / "research" / "README.md").is_file())
            self.assertTrue((destination / "templates" / "TERRAIN-BIOME-SPEC.md").is_file())
            self.assertTrue((destination / "SKILL_ROUTER.md").is_file())
            filtered = json.loads((destination / "configs" / "skill-catalog.json").read_text(encoding="utf-8"))
            self.assertEqual(len(names), filtered["target_skill_count"])
            self.assertEqual(set(names), {item["slug"] for item in filtered["skills"]})
            subset_packs = json.loads((destination / "configs" / "skill-packs.json").read_text(encoding="utf-8"))
            self.assertEqual(1, len(subset_packs["packs"]))
            manifest = json.loads((destination / "skill-subset-manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(set(names), set(manifest["skills"]))
            self.assertTrue(destination.with_suffix(".zip").is_file())


if __name__ == "__main__":
    unittest.main()
