#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

Writes a single original one-line excuse (at most 160 characters) to
/output/entry.txt. Python standard library only; deterministic.
"""

import os

LINE = "My smartwatch says I died in my sleep, so I'm calling in sick \u2014 and who am I to argue with the data?"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
