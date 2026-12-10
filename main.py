#!/usr/bin/env python3
"""Funniest error message for real life.

Writes the entry to /output/entry.txt, falling back to output/entry.txt
when /output is not writable. The line stays within 180 characters.
"""

import os

ENTRY = (
    "Error 0x2F41: Motivation not found — the task opened Monday has been "
    "rescheduled to tomorrow for the ninth day running."
)
LIMIT = 180


def main() -> None:
    assert ENTRY, "entry must be non-empty"
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
