from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class UnifiedGrowthBuilderTests(unittest.TestCase):
    def test_growth_skill_and_supporting_runbook_are_in_this_repo(self):
        required = [
            "roblox-growth-intelligence-agent/SKILL.md",
            "roblox-growth-intelligence-agent/BLOXBOT-INSTRUCTIONS.md",
            "roblox-growth-intelligence-agent/docs/ROBLOX-DISCOVERY-MODEL.md",
            "roblox-growth-intelligence-agent/docs/SOURCE-QUALITY.md",
            "roblox-growth-intelligence-agent/docs/PROGRESSION-LOOP-PLAYBOOK.md",
            "roblox-growth-intelligence-agent/docs/BUILD-IMPLEMENTATION-HANDOFF.md",
            "roblox-growth-intelligence-agent/workflows/GROWTH-OPERATOR-RUNBOOK.md",
            "roblox-growth-intelligence-agent/tools/game_intelligence/collector.py",
            "roblox-growth-intelligence-agent/tools/progression_intelligence/economy.py",
            "roblox-growth-intelligence-agent/LICENSE",
        ]
        for relative in required:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file(), relative)

    def test_growth_and_builder_skills_cross_link_locally(self):
        growth = (ROOT / "roblox-growth-intelligence-agent/SKILL.md").read_text(encoding="utf-8")
        builder = (ROOT / "roblox-game-builder/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("../roblox-game-builder/SKILL.md", growth)
        self.assertIn("../roblox-growth-intelligence-agent/SKILL.md", builder)

    def test_main_docs_describe_one_repository(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        integration = (ROOT / "references/ROBLOX-GROWTH-INTEGRATION.md").read_text(encoding="utf-8")
        for content in (readme, integration):
            self.assertIn("single repository", content.lower())
            self.assertNotIn("Install both repositories", content)

if __name__ == "__main__":
    unittest.main()