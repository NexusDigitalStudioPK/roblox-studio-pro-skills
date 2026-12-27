from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ACTIVE = [
    "roblox-game-builder",
    "roblox-gameplay-systems",
    "roblox-networking-engineer",
    "roblox-world-architect",
    "roblox-3d-modeling",
    "roblox-animation-rig",
    "roblox-custom-vfx",
    "roblox-ui",
    "roblox-progression-builder",
    "roblox-player-analytics",
    "roblox-automated-qa",
    "roblox-security-engineer",
]


class LeanPackTests(unittest.TestCase):
    def test_active_manifests_are_short_and_reference_shared_contract(self) -> None:
        catalog = json.loads((ROOT / "configs/skill-catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(12, catalog["target_skill_count"])
        self.assertEqual(ACTIVE, [item["slug"] for item in catalog["skills"]])
        for slug in ACTIVE:
            with self.subTest(skill=slug):
                path = ROOT / slug / "SKILL.md"
                self.assertTrue(path.is_file())
                source = path.read_text(encoding="utf-8")
                self.assertLess(len(source.splitlines()), 150)
                self.assertTrue(source.startswith("---\n"))
                self.assertIn(f"name: {slug}", source)
                self.assertIn("../AGENT_EXECUTION_CONTRACT.md", source)
                self.assertIn("## Use when", source)
                self.assertIn("## References", source)
        for legacy_manifest in ROOT.glob("roblox-*/SKILL.md"):
            with self.subTest(legacy_manifest=legacy_manifest):
                self.assertLess(len(legacy_manifest.read_text(encoding="utf-8").splitlines()), 150)

    def test_active_skill_references_resolve_and_reel_framing_is_absent(self) -> None:
        for slug in ACTIVE:
            source = (ROOT / slug / "SKILL.md").read_text(encoding="utf-8")
            for relative in re.findall(r"`((?:references|playbooks)/[A-Za-z0-9_./-]+)`", source):
                self.assertTrue((ROOT / slug / relative).is_file(), f"{slug}: {relative}")
            lowered = source.lower()
            self.assertNotIn("instagram.com/reel", lowered)
            self.assertNotIn("source reel", lowered)

    def test_router_and_readme_match_active_catalog(self) -> None:
        router = (ROOT / "SKILL_ROUTER.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for slug in ACTIVE:
            with self.subTest(skill=slug):
                self.assertIn(f"{slug}/SKILL.md", router)
                self.assertIn(f"[Open skill]({slug}/SKILL.md)", readme)
        self.assertIn("Load only the smallest relevant skill set", router)
        self.assertIn("legacy 41-skill", readme.lower())

    def test_pack_catalog_and_zero_budget_are_consistent(self) -> None:
        catalog = json.loads((ROOT / "configs/skill-catalog.json").read_text(encoding="utf-8"))
        packs = json.loads((ROOT / "configs/skill-packs.json").read_text(encoding="utf-8"))
        standards = json.loads((ROOT / "configs/quality-standards.json").read_text(encoding="utf-8"))
        zero = json.loads((ROOT / "configs/zero-budget.json").read_text(encoding="utf-8"))
        defaults = json.loads((ROOT / "configs/default-game-config.json").read_text(encoding="utf-8"))
        known = {item["slug"] for item in catalog["skills"]}
        self.assertEqual(12, standards["target_skill_count"])
        self.assertEqual(149, standards["max_skill_lines"])
        self.assertEqual(set(catalog["core_skills"]), set(packs["baseline_skills"]))
        self.assertIn(packs["default_pack"], {item["id"] for item in packs["packs"]})
        for pack in packs["packs"]:
            self.assertTrue(set(pack["skills"]).issubset(known))
        self.assertEqual(0, zero["currency_budget_usd"])
        self.assertEqual(0, zero["robux_budget"])
        self.assertFalse(zero["allow_paid_assets"])
        self.assertFalse(zero["allow_paid_plugins"])
        self.assertTrue(defaults["defaults"]["publishing_requires_approval"])

    def test_demo_and_routing_evals_remain_real_and_well_formed(self) -> None:
        project = json.loads((ROOT / "examples/territory-demo/default.project.json").read_text(encoding="utf-8"))
        self.assertEqual("RobloxStudioProV2TerritoryDemo", project["name"])
        server = (ROOT / "examples/territory-demo/src/ServerScriptService/TerritoryCapture.server.luau").read_text(encoding="utf-8")
        client = (ROOT / "examples/territory-demo/src/StarterPlayer/StarterPlayerScripts/TerritoryCapture.client.luau").read_text(encoding="utf-8")
        self.assertTrue(server.startswith("--!strict"))
        self.assertTrue(client.startswith("--!strict"))
        self.assertIn("HumanoidRootPart", server)
        self.assertNotIn("clientPosition", server)
        evals = json.loads((ROOT / "tests/evals/skill-routing.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(evals["cases"]), 5)
        ids = [case["id"] for case in evals["cases"]]
        self.assertEqual(len(ids), len(set(ids)))
        for case in evals["cases"]:
            self.assertTrue(set(case["expected_skills"]).issubset(set(ACTIVE)))

    def test_reference_examples_use_real_roblox_apis_and_failure_guards(self) -> None:
        combat = (ROOT / "roblox-gameplay-systems/references/combat-remote-contract.md").read_text(encoding="utf-8")
        npc = (ROOT / "roblox-gameplay-systems/references/npc-pathfinding.md").read_text(encoding="utf-8")
        saving = (ROOT / "roblox-automated-qa/references/data-persistence-patterns.md").read_text(encoding="utf-8")
        vfx = (ROOT / "roblox-custom-vfx/references/particle-beam-trail-recipes.md").read_text(encoding="utf-8")
        ui = (ROOT / "roblox-ui/references/responsive-ui-and-input.md").read_text(encoding="utf-8")
        animation = (ROOT / "roblox-animation-rig/references/animation-and-retargeting.md").read_text(encoding="utf-8")
        self.assertIn("OnServerEvent", combat)
        self.assertIn("Workspace:Raycast", combat)
        self.assertIn("PathfindingService:CreatePath", npc)
        self.assertIn("Path.Status", npc)
        self.assertIn("UpdateAsync", saving)
        self.assertIn("pcall", saving)
        self.assertIn("Debris:AddItem", vfx)
        self.assertIn("ContextActionService:BindAction", ui)
        self.assertIn("LoadAnimation(animation)", animation)

    def test_repository_safety_and_state_claims_are_preserved(self) -> None:
        state = (ROOT / "PROJECT_STATE.md").read_text(encoding="utf-8")
        rules = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        contract = (ROOT / "AGENT_EXECUTION_CONTRACT.md").read_text(encoding="utf-8")
        self.assertIn("NOT YET INSPECTED", state)
        self.assertIn("UNKNOWN", state)
        self.assertIn("$0 and 0 Robux", rules)
        self.assertIn("Never publish", rules)
        self.assertIn("not the same as a live Roblox Studio change", rules)
        self.assertIn("server owns damage, currency, XP, rewards", contract)
        self.assertIn("token efficiency", contract.lower())

    def test_template_index_and_csv_schemas_remain_valid(self) -> None:
        index = (ROOT / "templates/README.md").read_text(encoding="utf-8")
        names = [
            "SECURITY-THREAT-MODEL.md", "QA-TEST-PLAN.md", "PERFORMANCE-BASELINE.md",
            "ANALYTICS-METRIC-DICTIONARY.csv", "MONETIZATION-REVIEW.md",
            "WORLD-DESIGN-REVIEW.md", "LIVEOPS-RUNBOOK.md",
            "AUDIO-CINEMATIC-CUE-SHEET.csv", "INVENTORY-ITEM-SCHEMA.md",
            "QUEST-STATE-MACHINE.md", "PROGRESSION-DESIGN.md",
            "NPC-AI-BEHAVIOR-SPEC.md", "PROCEDURAL-CONTENT-GENERATION-SPEC.md",
            "CAMERA-CONTROLLER-SPEC.md", "VEHICLE-SYSTEM-DESIGN.md",
            "PLAYER-COMMUNICATION-SAFETY-REVIEW.md", "UI-MOTION-SPEC.md",
            "SPRITESHEET-TECH-SPEC.md", "ENVIRONMENT-LIGHTING-BRIEF.md",
            "SFX-MIX-PLAN.md", "ECONOMY-SIMULATION-WORKSHEET.md",
            "BUILD-RELEASE-CHECKLIST.md",
        ]
        for name in names:
            with self.subTest(template=name):
                self.assertIn(name, index)
                self.assertGreater((ROOT / "templates" / name).stat().st_size, 100)
        for name in ("ANALYTICS-METRIC-DICTIONARY.csv", "AUDIO-CINEMATIC-CUE-SHEET.csv"):
            with self.subTest(template=name):
                with (ROOT / "templates" / name).open(encoding="utf-8", newline="") as handle:
                    rows = list(csv.reader(handle))
                self.assertGreaterEqual(len(rows), 2)
                self.assertEqual(len(rows[0]), len(set(rows[0])))
                self.assertTrue(all(field.strip() for field in rows[0]))
                self.assertEqual(len(rows[0]), len(rows[1]))

    def test_registry_is_not_tied_to_legacy_bloxbot_count(self) -> None:
        catalog = json.loads((ROOT / "configs/skill-catalog.json").read_text(encoding="utf-8"))
        packs = json.loads((ROOT / "configs/skill-packs.json").read_text(encoding="utf-8"))
        self.assertEqual(12, len(catalog["skills"]))
        self.assertEqual(7, len(packs["packs"]))
        self.assertEqual(set(packs["baseline_skills"]), set(catalog["core_skills"]))

    def test_creator_preferences_and_world_research_are_retained(self) -> None:
        preferences = (ROOT / "CREATOR_PREFERENCES.md").read_text(encoding="utf-8")
        memory = (ROOT / "core/memory/creator-preferences.md").read_text(encoding="utf-8")
        research = (ROOT / "research/PHYSICS-TERRAIN-3D-WORLD.md").read_text(encoding="utf-8")
        networking = (ROOT / "roblox-networking-engineer/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("$0 and 0 Robux", preferences)
        self.assertIn("confirmed", memory.lower())
        self.assertIn("Jolt", research)
        self.assertIn("not a drop-in Roblox Luau runtime", networking)
        self.assertTrue((ROOT / "scripts/UIWindowManager.luau").is_file())



    def test_every_legacy_skill_has_a_merge_destination_and_reel_alias_is_retired(self) -> None:
        merge_map = (ROOT / "docs/LEGACY-SKILL-MERGE-MAP.md").read_text(encoding="utf-8")
        legacy_slugs = re.findall(r"^\| `((?:roblox-)[a-z0-9-]+)` \|", merge_map, re.MULTILINE)
        self.assertEqual(41, len(legacy_slugs))
        self.assertEqual(41, len(set(legacy_slugs)))
        for slug in legacy_slugs:
            with self.subTest(archived=slug):
                self.assertTrue((ROOT / "references/legacy-skill-manifests" / f"{slug}.md").is_file())
        legacy_polish = (ROOT / "roblox-game-polish/SKILL.md").read_text(encoding="utf-8").lower()
        self.assertIn("legacy compatibility alias", legacy_polish)
        self.assertNotIn("instagram.com/reel", legacy_polish)
        self.assertNotIn("source reel", legacy_polish)

    def test_validators_and_duplicate_audit_execute(self) -> None:
        for script in ("validate_skills.py", "validate_evals.py", "audit_skill_content.py"):
            with self.subTest(script=script):
                result = subprocess.run(
                    [sys.executable, str(ROOT / "scripts" / script)],
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(0, result.returncode, result.stdout + result.stderr)

    def test_installer_and_subset_builder_copy_only_active_linked_references(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "installed"
            legacy = target / "roblox-user-custom"
            legacy.mkdir(parents=True)
            (legacy / "SKILL.md").write_text("user-owned folder", encoding="utf-8")
            install = subprocess.run(
                [sys.executable, str(ROOT / "scripts/install_skill_pack.py"), "--target", str(target)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(0, install.returncode, install.stdout + install.stderr)
            installed = sorted(path.name for path in target.glob("roblox-*") if (path / "SKILL.md").is_file())
            self.assertEqual(sorted(ACTIVE), sorted(slug for slug in installed if slug in ACTIVE))
            self.assertTrue((legacy / "SKILL.md").is_file())
            self.assertIn("pre-existing non-catalog skill folders were left untouched", install.stdout)
            self.assertTrue((target / "roblox-gameplay-systems/references/combat-remote-contract.md").is_file())
            self.assertFalse((target / "roblox-player-analytics/playbooks/DISCOVERY-PACKAGING-PLAYBOOK.md").exists())
            self.assertFalse((target / "references/legacy-skill-manifests").exists())

            subset = Path(temp) / "subset"
            build = subprocess.run(
                [sys.executable, str(ROOT / "scripts/build_skill_subset.py"),
                 "--pack", "art-and-presentation", "--output", str(subset)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(0, build.returncode, build.stdout + build.stderr)
            self.assertTrue((subset / "roblox-3d-modeling/references/character-and-creature-production.md").is_file())
            self.assertFalse((subset / "roblox-3d-modeling/scripts/hy3d_shape.py").exists())
            self.assertFalse((subset / "references/legacy-skill-manifests").exists())


if __name__ == "__main__":
    unittest.main()
