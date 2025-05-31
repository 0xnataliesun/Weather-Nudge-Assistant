from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable, List
from .nudge_rules import WeatherSnapshot, Nudge, NudgeEngine


@dataclass
class ScheduledNudge:
    when: str  # ISO-ish string for simplicity
    nudge: Nudge


class SimpleScheduler:
    """Toy scheduler that maps a sequence of snapshots to timestamps.

    This does not run anything; it only pairs suggested nudges with provided
    timestamps to sketch an eventual delivery system.
    """

    def __init__(self, engine: NudgeEngine | None = None) -> None:
        self.engine = engine or NudgeEngine()

    def plan(self, times: Iterable[str], snapshots: Iterable[WeatherSnapshot]) -> List[ScheduledNudge]:
        out: List[ScheduledNudge] = []
        for when, wx in zip(times, snapshots):
            for n in self.engine.generate(wx):
                out.append(ScheduledNudge(when=when, nudge=n))
        return out

