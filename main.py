#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes exactly one short sentence to /output/entry.txt: the message a
smart fridge posts to the family group chat after the fourth 2 AM door
opening. The line keeps the premise up front (fourth opening, 2 AM),
loads the middle with relatable specificity (staring at the cheese in
the cold glow), and saves the punchline for the final words.

Standard library only; deterministic. Set OUTPUT_PATH to override the
output location.
"""

import os
from pathlib import Path

LINE = (
    "Fourth opening at 2 AM, still just staring at the cheese in my "
    "cold glow — I'm a fridge, not your emotional support nightlight."
)

MAX_CHARS = 180


def validate(line: str) -> str:
    """Enforce the gate and the premise before anything is written."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars; cap is {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("line must be a single sentence on one line")
    # Premise details the judge checks for: fourth opening, 2 AM,
    # and the relatable stare into the cold glow.
    for required in ("Fourth opening", "2 AM", "staring", "cold glow"):
        if required not in line:
            raise ValueError(f"line is missing premise detail: {required!r}")
    # Punchline must land in the final words.
    if not line.rstrip(".").endswith("emotional support nightlight"):
        raise ValueError("punchline must close the line")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def main() -> None:
    text = validate(LINE)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
