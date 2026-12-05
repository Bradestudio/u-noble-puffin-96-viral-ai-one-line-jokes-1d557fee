#!/usr/bin/env python3
"""Viral AI One-Line Jokes — one original one-line joke, plain text.

Writes exactly one line (86 characters, single line, no trailing blank
line beyond the final newline) to entry.txt.
Stdlib only, deterministic, no network, no reads outside the repo.
"""

import os

JOKE = "I bought a standing desk to fix my posture; now I just slouch at a healthier altitude."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
