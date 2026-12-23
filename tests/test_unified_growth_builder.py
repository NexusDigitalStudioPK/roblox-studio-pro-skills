from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class UnifiedGrowthBuilderTests(unittest.TestCase):
    def test_growth_skill_and_supporting_runbook_are_in_this_repo(self):
        required = [
            "roblox-player-analytics/SKILL.md",
            "roblox-player-analytics/BLOXBOT-INSTRUCTIONS.md",
            "roblox-player-analytics/docs/ROBLOX-DISCOVERY-MODEL.md",
            "roblox-player-analytics/docs/SOURCE-QUALITY.md",
            "roblox-player-analytics/docs/PROGRESSION-LOOP-PLAYBOOK.md",
            "roblox-player-analytics/docs/BUILD-IMPLEMENTATION-HANDOFF.md",
            "roblox-player-analytics/workflows/GROWTH-OPERATOR-RUNBOOK.md",
            "roblox-player-analytics/tools/game_intelligence/collector.py",
            "roblox-player-analytics/tools/progression_intelligence/economy.py",
            "roblox-player-analytics/LICENSE",
        ]
        for relative in required:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file(), relative)

    def test_growth_and_builder_skills_cross_link_locally(self):
        growth = (ROOT / "roblox-player-analytics/SKILL.md").read_text(encoding="utf-8")
        builder = (ROOT / "roblox-game-builder/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("../roblox-game-builder/SKILL.md", growth)
        self.assertIn("../roblox-player-analytics/SKILL.md", builder)

    def test_main_docs_describe_one_repository(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        integration = (ROOT / "references/ROBLOX-GROWTH-INTEGRATION.md").read_text(encoding="utf-8")
        for content in (readme, integration):
            self.assertIn("single repository", content.lower())
            self.assertNotIn("Install both repositories", content)

if __name__ == "__main__":
    unittest.main()