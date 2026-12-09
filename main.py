#!/usr/bin/env python3
"""Friday 5 PM Hotfix: write the sharpest one-line commit message.

Writes exactly one line -- the git commit message for a Friday 5 PM
production hotfix -- to /output/entry.txt.
"""

import os

LINE = "fix: Friday 5pm deploy stops killing prod"


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > 100:
        raise ValueError("commit line must be 1-100 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
