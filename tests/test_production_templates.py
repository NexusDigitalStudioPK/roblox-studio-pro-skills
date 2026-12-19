from __future__ import annotations

import csv
import io
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = ROOT / "templates"
REQUIRED = [
    "PROJECT-BRIEF.md",
    "CORE-LOOP.md",
    "FEATURE-IMPLEMENTATION-PLAN.md",
    "REMOTE-CONTRACT.md",
    "DATA-SCHEMA-MIGRATION.md",
    "PROGRESSION-DESIGN.md",
    "MONETIZATION-CATALOG.csv",
    "ASSET-PROVENANCE-REGISTER.csv",
    "ANIMATION-BEAT-SHEET.csv",
    "VFX-SFX-CUE-SHEET.csv",
    "QA-TEST-MATRIX.csv",
    "PLAYTEST-SESSION.md",
    "LIVEOPS-EVENT.md",
    "BUG-REPORT.md",
    "RELEASE-READINESS.md",
    "CHANGE-REPORT.md",
]


class ProductionTemplateTests(unittest.TestCase):
    def test_all_production_templates_exist_and_are_nonempty(self):
        for name in REQUIRED:
            with self.subTest(template=name):
                path = TEMPLATE_DIR / name
                self.assertTrue(path.is_file(), name)
                self.assertGreater(path.stat().st_size, 100, name)

    def test_template_index_references_every_template(self):
        index = (TEMPLATE_DIR / "README.md").read_text(encoding="utf-8")
        for name in REQUIRED:
            with self.subTest(template=name):
                self.assertIn(name, index)

    def test_csv_templates_have_unique_headers_and_example_row(self):
        for name in [p for p in REQUIRED if p.endswith(".csv")]:
            with self.subTest(template=name):
                rows = list(csv.reader(io.StringIO((TEMPLATE_DIR / name).read_text(encoding="utf-8"))))
                self.assertGreaterEqual(len(rows), 2)
                self.assertEqual(len(rows[0]), len(set(rows[0])))
                self.assertTrue(all(header.strip() for header in rows[0]))
                self.assertEqual(len(rows[0]), len(rows[1]))

    def test_builder_and_root_readme_route_agents_to_template_library(self):
        builder = (ROOT / "roblox-game-builder/SKILL.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("../templates/FEATURE-IMPLEMENTATION-PLAN.md", builder)
        self.assertIn("templates/README.md", readme)

    def test_execution_is_not_gated_by_templates_or_plan_only_behavior(self):
        builder = (ROOT / "roblox-game-builder/SKILL.md").read_text(encoding="utf-8")
        contract = (ROOT / "AGENT_EXECUTION_CONTRACT.md").read_text(encoding="utf-8")
        bot = (ROOT / "roblox-growth-intelligence-agent/BLOXBOT-INSTRUCTIONS.md").read_text(encoding="utf-8")
        self.assertIn("Templates are optional", builder)
        self.assertIn("a plan-only response is a failure", builder)
        self.assertIn("Action is the deliverable", contract)
        self.assertIn("write-capable Studio operation", contract)
        self.assertIn("Non-negotiable: do the requested work", bot)
        self.assertIn("No plan-only trap", bot)
        self.assertIn("no write-capable Studio operation is exposed", bot)
        self.assertLess(len(bot), 12000)

    def test_specialist_skills_reference_domain_templates(self):
        progression = (ROOT / "roblox-progression-builder/SKILL.md").read_text(encoding="utf-8")
        gameplay = (ROOT / "roblox-gameplay-systems/SKILL.md").read_text(encoding="utf-8")
        vfx = (ROOT / "roblox-custom-vfx/SKILL.md").read_text(encoding="utf-8")
        quality = (ROOT / "roblox-quality-fiver/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("../templates/PROGRESSION-DESIGN.md", progression)
        self.assertIn("../templates/REMOTE-CONTRACT.md", gameplay)
        self.assertIn("../templates/VFX-SFX-CUE-SHEET.csv", vfx)
        self.assertIn("../templates/QA-TEST-MATRIX.csv", quality)


if __name__ == "__main__":
    unittest.main()
