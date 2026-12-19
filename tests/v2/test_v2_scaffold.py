from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NEW_SKILLS = [
    "roblox-security-engineer",
    "roblox-automated-qa",
    "roblox-player-analytics",
    "roblox-monetization-engineer",
    "roblox-world-architect",
    "roblox-performance-engineer",
    "roblox-liveops-manager",
    "roblox-audio-cinematic-director",
]


class V2ScaffoldTests(unittest.TestCase):
    def test_all_v2_skills_have_manifest_and_workflow(self) -> None:
        for skill in NEW_SKILLS:
            with self.subTest(skill=skill):
                path = ROOT / skill / "SKILL.md"
                self.assertTrue(path.is_file(), f"missing {path}")
                content = path.read_text(encoding="utf-8")
                self.assertTrue(content.startswith("---\n"))
                frontmatter = content.split("---", 2)[1]
                self.assertIn("name:", frontmatter)
                self.assertIn("description:", frontmatter)
                self.assertIn("## Mission", content)
                self.assertIn("## Workflow", content)

    def test_router_references_all_v2_skills(self) -> None:
        router = (ROOT / "SKILL_ROUTER.md").read_text(encoding="utf-8")
        for skill in NEW_SKILLS:
            with self.subTest(skill=skill):
                self.assertIn(f"{skill}/SKILL.md", router)

    def test_configs_are_valid_and_zero_budget_by_default(self) -> None:
        zero = json.loads((ROOT / "configs/zero-budget.json").read_text(encoding="utf-8"))
        default = json.loads((ROOT / "configs/default-game-config.json").read_text(encoding="utf-8"))
        standards = json.loads((ROOT / "configs/quality-standards.json").read_text(encoding="utf-8"))
        self.assertEqual(zero["currency_budget_usd"], 0)
        self.assertEqual(zero["robux_budget"], 0)
        self.assertFalse(zero["allow_paid_assets"])
        self.assertFalse(zero["allow_paid_plugins"])
        self.assertTrue(default["defaults"]["publishing_requires_approval"])
        self.assertEqual(set(NEW_SKILLS), set(standards["required_new_v2_skills"]))

    def test_demo_is_a_strict_rojo_project_and_evals_are_present(self) -> None:
        project = json.loads((ROOT / "examples/territory-demo/default.project.json").read_text(encoding="utf-8"))
        self.assertEqual(project["name"], "RobloxStudioProV2TerritoryDemo")
        server = (ROOT / "examples/territory-demo/src/ServerScriptService/TerritoryCapture.server.luau").read_text(encoding="utf-8")
        client = (ROOT / "examples/territory-demo/src/StarterPlayer/StarterPlayerScripts/TerritoryCapture.client.luau").read_text(encoding="utf-8")
        self.assertTrue(server.startswith("--!strict"))
        self.assertTrue(client.startswith("--!strict"))
        self.assertIn("HumanoidRootPart", server)
        self.assertNotIn("clientPosition", server)
        evals = json.loads((ROOT / "tests/evals/skill-routing.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(evals["cases"]), 5)

    def test_shared_memory_does_not_claim_live_game_was_inspected(self) -> None:
        state = (ROOT / "PROJECT_STATE.md").read_text(encoding="utf-8")
        self.assertIn("NOT YET INSPECTED", state)
        self.assertIn("UNKNOWN", state)

    def test_root_agent_rules_preserve_approval_boundaries(self) -> None:
        rules = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("$0 and 0 Robux", rules)
        self.assertIn("Never publish", rules)
        self.assertIn("not the same as a live Roblox Studio change", rules)


if __name__ == "__main__":
    unittest.main()
