import sys
from pathlib import Path

GROWTH_ROOT = Path(__file__).resolve().parents[1] / "roblox-growth-intelligence-agent"
if str(GROWTH_ROOT) not in sys.path:
    sys.path.insert(0, str(GROWTH_ROOT))

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from tools.progression_intelligence.economy import ConfigError, simulate_progression
from tools.progression_intelligence.cli import main as cli_main


def sample_config():
    return {
        "schema_version": "1.0",
        "game_name": "Sample Arena",
        "currency_name": "Credits",
        "evidence": {
            "type": "OBSERVATION",
            "description": "Illustrative test data only; not a live game measurement.",
        },
        "scenarios": [{
            "name": "casual",
            "currency_earned_per_hour": 100,
            "recurring_currency_spent_per_hour": 20,
            "average_session_minutes": 20,
            "sessions_per_week": 3,
        }],
        "milestones": [
            {"id": "first_upgrade", "name": "First Upgrade", "cost": 80},
            {"id": "first_cosmetic", "name": "First Cosmetic", "cost": 200},
        ],
        "guardrails": {
            "first_milestone_max_sessions": 1,
            "max_stage_time_multiple": 3,
        },
    }


class ProgressionSimulationTests(unittest.TestCase):
    def test_calculates_cumulative_progression_time(self):
        milestones = simulate_progression(sample_config())["scenarios"][0]["tracks"][0]["milestones"]
        self.assertEqual(milestones[0]["cumulative_hours_to_reach"], 1.0)
        self.assertEqual(milestones[0]["cumulative_sessions_to_reach"], 3.0)
        self.assertEqual(milestones[1]["cumulative_hours_to_reach"], 3.5)
        self.assertAlmostEqual(milestones[1]["cumulative_active_weeks_to_reach"], 3.5)

    def test_flags_first_milestone_guardrail(self):
        flags = simulate_progression(sample_config())["scenarios"][0]["tracks"][0]["milestones"][0]["flags"]
        self.assertIn("FIRST_GOAL_EXCEEDS_SESSION_GUARDRAIL", [item["code"] for item in flags])

    def test_non_positive_net_rate_marks_positive_cost_milestones_unreachable(self):
        config = sample_config()
        config["scenarios"][0]["recurring_currency_spent_per_hour"] = 100
        scenario = simulate_progression(config)["scenarios"][0]
        self.assertIn("NON_POSITIVE_NET_CURRENCY_RATE", [item["code"] for item in scenario["flags"]])
        self.assertIsNone(scenario["tracks"][0]["milestones"][0]["cumulative_hours_to_reach"])
        self.assertIn("MILESTONE_UNREACHABLE", [item["code"] for item in scenario["tracks"][0]["milestones"][0]["flags"]])

    def test_supports_independent_tracks(self):
        config = sample_config()
        config["milestones"].append({"id": "rank_one", "name": "Rank One", "cost": 40, "track": "rank"})
        tracks = simulate_progression(config)["scenarios"][0]["tracks"]
        self.assertEqual({item["name"] for item in tracks}, {"main", "rank"})

    def test_rejects_negative_costs(self):
        config = sample_config()
        config["milestones"][0]["cost"] = -1
        with self.assertRaises(ConfigError):
            simulate_progression(config)

    def test_rejects_missing_evidence(self):
        config = sample_config()
        config["evidence"]["description"] = " "
        with self.assertRaises(ConfigError):
            simulate_progression(config)

    def test_rejects_duplicate_milestone_ids_on_same_track(self):
        config = sample_config()
        config["milestones"].append({"id": "first_upgrade", "name": "Duplicate", "cost": 30})
        with self.assertRaises(ConfigError):
            simulate_progression(config)

    def test_zero_cost_milestone_is_immediate(self):
        config = sample_config()
        config["milestones"][0]["cost"] = 0
        milestones = simulate_progression(config)["scenarios"][0]["tracks"][0]["milestones"]
        self.assertEqual(milestones[0]["cumulative_hours_to_reach"], 0.0)


    def test_starting_balance_reduces_time_to_first_and_later_milestones(self):
        config = sample_config()
        config["starting_balance"] = 60
        milestones = simulate_progression(config)["scenarios"][0]["tracks"][0]["milestones"]
        self.assertAlmostEqual(milestones[0]["cumulative_hours_to_reach"], 0.25)
        self.assertAlmostEqual(milestones[1]["cumulative_hours_to_reach"], 2.75)
        self.assertAlmostEqual(milestones[1]["incremental_hours_to_earn"], 2.5)

    def test_rejects_non_finite_currency_rates(self):
        config = sample_config()
        config["scenarios"][0]["currency_earned_per_hour"] = float("inf")
        with self.assertRaises(ConfigError):
            simulate_progression(config)

    def test_cli_writes_json_report(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            source = Path(temp_dir) / "input.json"
            target = Path(temp_dir) / "out" / "report.json"
            source.write_text(json.dumps(sample_config()), encoding="utf-8")
            self.assertEqual(cli_main([str(source), "--output", str(target)]), 0)
            self.assertEqual(json.loads(target.read_text(encoding="utf-8"))["report_type"],
                             "roblox_progression_economy_simulation")

    def test_cli_refuses_to_overwrite_input(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            source = Path(temp_dir) / "input.json"
            original = json.dumps(sample_config())
            source.write_text(original, encoding="utf-8")
            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr):
                code = cli_main([str(source), "--output", str(source)])
            self.assertEqual(code, 2)
            self.assertEqual(source.read_text(encoding="utf-8"), original)


if __name__ == "__main__":
    unittest.main()
