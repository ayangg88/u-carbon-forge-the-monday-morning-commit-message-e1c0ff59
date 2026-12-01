#!/usr/bin/env python3
"""The Monday Morning Commit Message.

Writes the winning one-line commit message to /output/entry.txt.
"""

import os

# The joke: the Monday deploy is a revert of Friday's revert of the deploy
# that broke prod Friday — a perfect loop of weekend deployments undoing
# each other, told in one deadpan commit message.
ENTRY = "fix: reverted the Friday deploy that broke prod Monday, which was itself a revert of the deploy that broke prod Friday"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Write exactly the entry line, UTF-8, with no trailing newline so the
    # output stays within the 1-200 char gate.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
