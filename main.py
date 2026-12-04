#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single line — the funniest excuse for being late to work —
to /output/entry.txt. The gate requires UTF-8 text of 1 to 120
characters, not only whitespace.
"""

import os

EXCUSE = "Sorry I'm late \u2014 my smart speaker called in sick for me, so I came in to undo it."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    # Self-check the sealed gate before writing: 1-120 chars, not blank.
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError(f"excuse is {len(text)} chars, outside the 1-120 gate")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
