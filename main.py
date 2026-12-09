#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

Writes exactly one line (154 characters, limit 200) to /output/entry.txt
and verifies it by reading it back.
"""

import os
import sys

LINE = (
    "One star: the closed bathroom door. I can smell my human, hear my "
    "human, and scratch politely, yet management calls my rescue attempt "
    "a privacy violation."
)
EXPECTED_LENGTH = 154
MAX_LENGTH = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry must not contain control characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(f"entry length {len(line)} outside 1..{MAX_LENGTH}")
    if len(line) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry length {len(line)} != expected {EXPECTED_LENGTH}"
        )


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise ValueError("read-back verification failed")
    print(LINE)
    print(f"OK: {len(LINE)} chars written to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
