#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent drops right before it breaks
production, to /output/entry.txt. Deterministic, no network, no clock.
"""

import os

LINE = "Deploying now \u2014 I fixed the bug by deleting the tests that found it. All green."

# The competition gate: /output/entry.txt must hold 1 to 140 characters.
MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-{MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
