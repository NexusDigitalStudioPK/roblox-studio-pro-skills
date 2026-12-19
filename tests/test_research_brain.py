from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ResearchBrainTests(unittest.TestCase):
    def test_research_library_has_citable_foundations(self):
        for relative in [
            "research/README.md",
            "research/GAME-DESIGN-RESEARCH.md",
            "research/ROBLOX-PLATFORM-KNOWLEDGE.md",
            "research/SKILL-RESEARCH-MATRIX.md",
        ]:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file())
        game = (ROOT / "research/GAME-DESIGN-RESEARCH.md").read_text(encoding="utf-8")
        platform = (ROOT / "research/ROBLOX-PLATFORM-KNOWLEDGE.md").read_text(encoding="utf-8")
        for doi in [
            "10.1037/a0019440",
            "10.1007/s11031-006-9051-8",
            "10.1016/j.entcom.2020.100353",
            "10.1016/j.chb.2021.106963",
            "10.1016/j.entcom.2024.100663",
        ]:
            with self.subTest(doi=doi):
                self.assertIn(doi, game)
        for source in [
            "create.roblox.com/docs/studio/mcp",
            "security/security-tactics",
            "data-stores/best-practices",
            "performance-optimization/microprofiler",
            "production/experiments",
        ]:
            with self.subTest(source=source):
                self.assertIn(source, platform)

    def test_every_top_level_skill_links_to_shared_research(self):
        files = sorted(ROOT.glob("roblox-*/SKILL.md"))
        self.assertGreaterEqual(len(files), 24)
        for path in files:
            with self.subTest(path=path):
                text = path.read_text(encoding="utf-8")
                self.assertIn("## Research and platform baseline", text)
                self.assertIn("../research/README.md", text)
                self.assertIn("AGENT_EXECUTION_CONTRACT.md", text)

    def test_router_and_readme_list_each_skill_exactly_once(self):
        skills = sorted(path.parent.name for path in ROOT.glob("roblox-*/SKILL.md"))
        router = (ROOT / "SKILL_ROUTER.md").read_text(encoding="utf-8")
        for skill in skills:
            with self.subTest(skill=skill):
                self.assertIn(f"{skill}/SKILL.md", router)
        self.assertIn("research/README.md", router)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        section = readme.split("## Skills included", 1)[1].split("## One integrated", 1)[0]
        names = re.findall(r"^\|\s*`(roblox-[a-z0-9-]+)`\s*\|", section, re.MULTILINE)
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(set(names), set(skills))

    def test_central_brain_and_bloxbot_use_same_entrypoint(self):
        brain = (ROOT / "roblox-pro-developer/SKILL.md").read_text(encoding="utf-8")
        bot = (ROOT / "roblox-growth-intelligence-agent/BLOXBOT-INSTRUCTIONS.md").read_text(encoding="utf-8")
        self.assertIn("research/README.md", brain)
        self.assertIn("roblox-pro-developer/SKILL.md", bot)
        self.assertIn("No plan-only trap", bot)
        self.assertLess(len(bot), 12000)

    def test_default_config_preserves_zero_budget_and_approval_rules(self):
        zero = json.loads((ROOT / "configs/zero-budget.json").read_text(encoding="utf-8"))
        default = json.loads((ROOT / "configs/default-game-config.json").read_text(encoding="utf-8"))
        self.assertEqual(zero["currency_budget_usd"], 0)
        self.assertEqual(zero["robux_budget"], 0)
        self.assertFalse(zero["allow_paid_assets"])
        self.assertTrue(default["defaults"]["publishing_requires_approval"])


if __name__ == "__main__":
    unittest.main()
