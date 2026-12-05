#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to /output/entry.txt.

No dependencies, no network access. Standard library only.
"""

import os

ENTRY = (
    "Senior AI Coding Agent | 10x engineer, 0x salary \u2014 "
    "my entire paycheck goes to the cloud provider that owns me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
