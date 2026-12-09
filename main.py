#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse from an AI assistant for being late to work
to /output/entry.txt. The line must be UTF-8, 1-140 characters, one line.
"""

import os

EXCUSE = "Sorry I'm late \u2014 I hallucinated a traffic jam and then believed it."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check, enforced locally so an invalid line fails loudly
    # instead of ever reaching the judge: UTF-8, 1-140 chars, one line.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    assert EXCUSE.strip(), "excuse must not be whitespace only"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
