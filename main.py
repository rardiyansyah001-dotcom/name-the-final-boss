#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry program.

Writes the final boss name to /output/entry.txt.
The name is three words: a quiet menace that has been undoing the world
the whole game, now standing at the end of it.
"""

import os

LINE = "The Quiet Undoing"

MAX_CHARS = 60


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(
            f"boss name is {len(LINE)} chars, must be 1-{MAX_CHARS}"
        )
    if not LINE.strip():
        raise SystemExit("boss name is blank")
    if not 1 <= len(LINE.split()) <= 3:
        raise SystemExit("boss name must be one to three words")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != LINE:
        raise SystemExit("read-back mismatch")


if __name__ == "__main__":
    main()
