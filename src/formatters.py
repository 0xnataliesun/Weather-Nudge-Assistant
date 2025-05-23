from typing import Iterable
from .nudge_rules import Nudge


def to_markdown(nudges: Iterable[Nudge]) -> str:
    lines = ["# Weather Nudges"]
    for n in nudges:
        lines.append(f"- [{n.tag}] {n.message} (p{n.priority})")
    return "\n".join(lines) + "\n"

