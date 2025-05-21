from dataclasses import dataclass
from typing import List, Optional


@dataclass
class WeatherSnapshot:
    temp_c: float
    precipitation_mm: float
    wind_kph: float
    condition: str  # e.g., "Clear", "Rain", "Snow"


@dataclass
class Nudge:
    message: str
    tag: str  # short key like "umbrella", "hydrate"
    priority: int = 1  # 1 = normal, 2 = high


class NudgeEngine:
    """Rule-based nudge engine.

    Given a weather snapshot, returns suggestions. Rules are intentionally
    simple and readable to encourage incremental tuning over time.
    """

    def __init__(self) -> None:
        self.rules = [
            self._rule_umbrella,
            self._rule_heat_hydration,
            self._rule_windy_secure,
            self._rule_cool_morning_windows,
        ]

    def generate(self, wx: WeatherSnapshot) -> List[Nudge]:
        nudges: List[Nudge] = []
        for rule in self.rules:
            nudge = rule(wx)
            if nudge is not None:
                nudges.append(nudge)
        return nudges

    # --- Rules ---
    def _rule_umbrella(self, wx: WeatherSnapshot) -> Optional[Nudge]:
        if wx.precipitation_mm >= 1.0 or wx.condition.lower() == "rain":
            return Nudge("Might rain — toss an umbrella in your bag.", "umbrella", 2)
        return None

    def _rule_heat_hydration(self, wx: WeatherSnapshot) -> Optional[Nudge]:
        if wx.temp_c >= 30.0:
            return Nudge("Hot day ahead — hydrate and consider sunscreen.", "hydrate", 2)
        return None

    def _rule_windy_secure(self, wx: WeatherSnapshot) -> Optional[Nudge]:
        if wx.wind_kph >= 40.0:
            return Nudge("Windy — secure balcony items or garden tools.", "windy", 1)
        return None

    def _rule_cool_morning_windows(self, wx: WeatherSnapshot) -> Optional[Nudge]:
        if 12.0 <= wx.temp_c <= 20.0 and wx.condition.lower() == "clear":
            return Nudge("Cool and clear — crack windows early to air out.", "windows", 1)
        return None

