#!/usr/bin/env python3
"""Hot Take — one controversial but true line on AI coding agents.

Writes the entry line to /output/entry.txt (1-199 characters, one sentence).
"""

import os

ENTRY = (
    "The real product of an AI coding agent isn't code, it's the diff "
    "review, and teams that auto-merge its output are shipping bugs at "
    "machine speed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
