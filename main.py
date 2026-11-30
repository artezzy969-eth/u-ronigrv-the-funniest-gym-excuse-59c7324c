#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun bounty entry.

Writes a single-line excuse for skipping the gym today.

Python 3.13 standard library only; no network access. The output is
fully deterministic: the same line on every run.
"""

import os
import sys

# The excuse: one line, 1-200 characters, payoff on the last few words.
LINE = (
    "Can't make the gym today — my arms are still shaking from carrying "
    "twelve bags of groceries in one trip yesterday, and I'm not wasting "
    "that PR on leg day."
)

MAX_LENGTH = 200


def validate(line: str) -> None:
    """Gate-check the entry line: 1-200 chars, single line, non-blank."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be 1-{MAX_LENGTH} characters, got {len(line)}"
        )


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
