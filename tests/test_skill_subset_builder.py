from __future__ import annotations
import importlib.util, json, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("subset_builder", ROOT / "scripts" / "build_skill_subset.py")
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class SkillSubsetBuilderTests(unittest.TestCase):
    def setUp(self): self.catalog, self.packs = MODULE.load_registry()
    def test_catalog_has_fifty_unique_skills(self):
        names = [item["slug"] for item in self.catalog["skills"]]
        self.assertEqual(50, len(names))
        self.assertEqual(len(names), len(set(names)))
    def test_pack_includes_baseline_and_dependencies(self):
        names = set(MODULE.resolve_skill_set(self.catalog, self.packs, "combat-and-abilities"))
        self.assertTrue(set(self.packs["baseline_skills"]).issubset(names))
        self.assertIn("roblox-combat-systems-engineer", names)
        self.assertIn("roblox-security-engineer", names)
    def test_custom_subset_includes_core_and_dependencies(self):
        names = set(MODULE.resolve_skill_set(self.catalog, self.packs, requested=["roblox-terrain-builder"]))
        self.assertIn("roblox-world-architect", names)
        self.assertTrue(set(self.packs["baseline_skills"]).issubset(names))
    def test_unknown_pack_and_skill_are_rejected(self):
        with self.assertRaises(ValueError): MODULE.resolve_skill_set(self.catalog, self.packs, "bad-pack")
        with self.assertRaises(ValueError): MODULE.resolve_skill_set(self.catalog, self.packs, requested=["bad-skill"])
    def test_subset_contains_shared_resources_and_zip(self):
        names = MODULE.resolve_skill_set(self.catalog, self.packs, requested=["roblox-terrain-builder"])
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "subset"
            MODULE.build_subset(ROOT, names, dest, self.catalog, "test", True)
            got = {p.parent.name for p in dest.glob("roblox-*/SKILL.md")}
            self.assertEqual(set(names), got)
            self.assertTrue((dest / "AGENT_EXECUTION_CONTRACT.md").is_file())
            self.assertTrue((dest / "research" / "README.md").is_file())
            self.assertTrue((dest / "templates" / "TERRAIN-BIOME-SPEC.md").is_file())
            self.assertTrue((dest / "SKILL_ROUTER.md").is_file())
            manifest = json.loads((dest / "skill-subset-manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(set(names), set(manifest["skills"]))
            self.assertTrue(dest.with_suffix(".zip").is_file())

if __name__ == "__main__": unittest.main()
