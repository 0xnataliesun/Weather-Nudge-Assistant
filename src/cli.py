import json
from typing import Any
from .nudge_rules import NudgeEngine, WeatherSnapshot
from .formatters import to_markdown


def parse_weather(obj: Any) -> WeatherSnapshot:
    return WeatherSnapshot(
        temp_c=float(obj.get("temp_c", 22.0)),
        precipitation_mm=float(obj.get("precipitation_mm", 0.0)),
        wind_kph=float(obj.get("wind_kph", 8.0)),
        condition=str(obj.get("condition", "Clear")),
    )


def main() -> None:
    import argparse

    p = argparse.ArgumentParser(description="Weather Nudge Assistant (mock)")
    p.add_argument("--weather-json", help="Inline JSON or @path/to/file.json")
    args = p.parse_args()

    if not args.weather_json:
        sample = {"temp_c": 28, "precipitation_mm": 0.2, "wind_kph": 10, "condition": "Clear"}
        wx = parse_weather(sample)
    else:
        src = args.weather_json
        if src.startswith("@"):
            with open(src[1:], "r", encoding="utf-8") as f:
                data = json.load(f)
        else:
            data = json.loads(src)
        wx = parse_weather(data)

    engine = NudgeEngine()
    nudges = engine.generate(wx)

    md = to_markdown(nudges)
    print(md, end="")


if __name__ == "__main__":
    main()
