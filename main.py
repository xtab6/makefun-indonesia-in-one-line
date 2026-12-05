#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry (program/v1).

Writes a single 196-character line promoting Indonesia to
/output/entry.txt (MAKEFUN_OUTPUT_DIR). Stdlib only, no network,
deterministic: the same line on every run.
"""

import os
import sys

LINE = (
    "In Indonesia, at 2 a.m. on Ijen, blue fire licks out of the crater "
    "as sulfur miners climb through the dark \u2014 by dawn you are eating "
    "breakfast above a turquoise lake, already checking flights back."
)


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 280) or not text.strip():
        print("entry line fails the 1-280 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line exactly, no trailing newline: the entry is judged
    # byte for byte, and a smaller text wins an exact tie on win rate.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
