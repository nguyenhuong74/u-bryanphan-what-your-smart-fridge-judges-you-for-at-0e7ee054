#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes exactly one short sentence to /output/entry.txt: the message a
smart fridge posts to the family group chat after the fourth 2 AM door
opening. The line keeps the premise up front (fourth opening, 2 AM),
loads the middle with relatable specificity (staring at the cheese in
the cold glow), and saves the punchline for the final words.
``validate`` enforces all of that mechanically: one sentence, every
premise beat present in narrative order, punchline closing the line.

Standard library only; deterministic. Set OUTPUT_PATH to override the
output location.
"""

import os
import re
from pathlib import Path

LINE = (
    "Fourth opening at 2 AM, still just staring at the cheese in my "
    "cold glow — I'm a fridge, not your emotional support nightlight."
)

MAX_CHARS = 180

# Premise beats in narrative order: the repeat offence, the hour, the
# pointless stare, then the punchline reframing the fridge's light.
PREMISE_BEATS = (
    "Fourth opening",
    "2 AM",
    "staring at the cheese",
    "cold glow",
    "emotional support nightlight",
)
PUNCHLINE = PREMISE_BEATS[-1]


def validate(line: str) -> str:
    """Enforce the gate and the premise before anything is written."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars; cap is {MAX_CHARS}")
    if "\n" in line or "\t" in line or "  " in line:
        raise ValueError("line must be one clean line, single-spaced")
    # Exactly one sentence: a single terminal '.' and no other
    # sentence-ending punctuation anywhere before it, so a stray
    # abbreviation or ellipsis cannot split the joke in two.
    if not line.endswith(".") or len(re.findall(r"[.!?]", line)) != 1:
        raise ValueError("line must be a single sentence ending in '.'")
    # Every premise beat present, and in order, so the setup is
    # established before the punchline tries to cash it in.
    positions = []
    for beat in PREMISE_BEATS:
        index = line.find(beat)
        if index == -1:
            raise ValueError(f"line is missing premise detail: {beat!r}")
        positions.append(index)
    if positions != sorted(positions):
        raise ValueError("premise beats must appear in narrative order")
    # Punchline must land in the final words, in the back half of
    # the line, with real setup in front of it.
    if not line[:-1].endswith(PUNCHLINE):
        raise ValueError("punchline must close the line")
    if positions[-1] < len(line) // 2:
        raise ValueError("punchline arrives before the setup is built")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def main() -> None:
    text = validate(LINE)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
