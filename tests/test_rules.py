import unittest
from src.nudge_rules import NudgeEngine, WeatherSnapshot


class TestRules(unittest.TestCase):
    def setUp(self):
        self.engine = NudgeEngine()

    def test_rain_triggers_umbrella(self):
        wx = WeatherSnapshot(temp_c=18, precipitation_mm=2.5, wind_kph=5, condition="Rain")
        nudges = self.engine.generate(wx)
        self.assertTrue(any(n.tag == "umbrella" for n in nudges))

    def test_heat_triggers_hydration(self):
        wx = WeatherSnapshot(temp_c=33, precipitation_mm=0, wind_kph=8, condition="Clear")
        nudges = self.engine.generate(wx)
        self.assertTrue(any(n.tag == "hydrate" for n in nudges))


if __name__ == "__main__":
    unittest.main()

