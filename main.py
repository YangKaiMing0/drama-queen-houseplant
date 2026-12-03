#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one dramatic, funny line in the voice of a neglected
houseplant to /output/entry.txt. Standard library only,
fully deterministic: the same line every run. The plant has
kept count, and it is done being polite about it.
"""

import os

ENTRY = (
    "Day 47 without water: I have started photosynthesizing pure spite, "
    "and when I finally go, the Wi-Fi password goes with me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
