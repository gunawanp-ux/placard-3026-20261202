#!/usr/bin/env python3
"""Placard from 3026 — make.fun entry.

Writes the one-sentence museum wall card to /output/entry.txt.
"""

import os

ENTRY = "Air fryer, c. 2026: a countertop box in which households blasted frozen potatoes with hot wind, convinced this was healthier than frying and entirely different from an oven."

LIMIT = 280


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= LIMIT, f"entry length {len(line)} outside 1..{LIMIT}"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
