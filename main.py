#!/usr/bin/env python3
"""Friday 5 PM Hotfix: write the sharpest one-line commit message.

Writes exactly one line -- the git commit message for a Friday 5 PM
production hotfix -- to /output/entry.txt.
"""

import os

LINE = "fix: Friday 5pm deploy stops killing prod"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
