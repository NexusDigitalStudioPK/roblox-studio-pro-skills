import unittest
import sys
from pathlib import Path

GROWTH_ROOT = Path(__file__).resolve().parents[1] / "roblox-growth-intelligence-agent"
if str(GROWTH_ROOT) not in sys.path:
    sys.path.insert(0, str(GROWTH_ROOT))

from tools.game_intelligence.collector import parse_place_id


class ParsePlaceIdTests(unittest.TestCase):
    def test_numeric_id(self):
        self.assertEqual(parse_place_id("12345"), 12345)

    def test_game_url(self):
        self.assertEqual(parse_place_id("https://www.roblox.com/games/12345/My-Game"), 12345)

    def test_rejects_non_roblox_host(self):
        with self.assertRaises(ValueError):
            parse_place_id("https://example.com/games/12345/game")

    def test_rejects_invalid_path(self):
        with self.assertRaises(ValueError):
            parse_place_id("https://www.roblox.com/catalog/12345/item")

    def test_rejects_zero(self):
        with self.assertRaises(ValueError):
            parse_place_id("0")


if __name__ == "__main__":
    unittest.main()
