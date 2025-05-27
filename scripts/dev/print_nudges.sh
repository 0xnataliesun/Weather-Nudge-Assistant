#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
PY="python3"

$PY - <<'PY'
from src.nudge_rules import NudgeEngine, WeatherSnapshot
from src.formatters import to_markdown

wx = WeatherSnapshot(temp_c=19, precipitation_mm=0.0, wind_kph=12, condition="Clear")
engine = NudgeEngine()
print(to_markdown(engine.generate(wx)), end="")
PY

