#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single original joke about being lazy to /output/entry.txt.
Standard library only, no network access, no files read outside the repo.
Deterministic: every run produces byte-identical output.
"""

import os

ENTRY = (
    "I set my alarm for 6 a.m. to seize the day, then seized the snooze "
    "button instead \u2014 the day has now filed a missing persons report."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
