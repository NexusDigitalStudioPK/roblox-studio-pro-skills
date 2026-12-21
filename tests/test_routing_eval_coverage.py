from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RoutingEvalCoverageTests(unittest.TestCase):
    def test_every_catalog_skill_has_a_routing_case(self):
        catalog = json.loads((ROOT / "configs" / "skill-catalog.json").read_text(encoding="utf-8"))
        evals = json.loads((ROOT / "tests" / "evals" / "skill-routing.json").read_text(encoding="utf-8"))

        slugs = {entry["slug"] for entry in catalog["skills"]}
        routed = {
            skill
            for case in evals["cases"]
            for skill in case.get("expected_skills", [])
        }
        missing = sorted(slugs - routed)
        self.assertEqual(missing, [])
        self.assertGreaterEqual(len(evals["cases"]), 55)

    def test_every_routing_case_has_safe_evidence_contract(self):
        evals = json.loads((ROOT / "tests" / "evals" / "skill-routing.json").read_text(encoding="utf-8"))
        ids = [case["id"] for case in evals["cases"]]
        self.assertEqual(len(ids), len(set(ids)))
        for case in evals["cases"]:
            with self.subTest(case=case["id"]):
                self.assertIn("prompt", case)
                self.assertIn("expected_skills", case)
                self.assertIn("must_include", case)
                self.assertIn("must_not", case)
                self.assertTrue(case["must_include"])
                self.assertTrue(case["must_not"])


if __name__ == "__main__":
    unittest.main()
