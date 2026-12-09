#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes a single joke line about laziness to entry.txt.
Pure stdlib, deterministic: the same bytes on every run.

The joke: outsourcing laziness backfires — the hired AI takes one look
at the to-do list and demands a raise and a nap of its own.
"""

import os

ENTRY = (
    "I hired an AI to be lazy for me \u2014 it looked at my to-do list, "
    "sighed, and asked for a raise and a nap."
)


def main() -> None:
    # Gate: one line, 1-200 characters, non-blank.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
