#!/usr/bin/env python3
"""One-star review of the closed bathroom door, by the dog outside it.

make.fun entry for "A Dog's One-Line Yelp Review": emits a single
154-character line (gate: 1-200) to /output/entry.txt.
"""

import os

REVIEW = (
    "One star: the closed bathroom door. I can smell my human, hear my "
    "human, and scratch politely, yet management calls my rescue attempt "
    "a privacy violation."
)
DESTINATION = "/output/entry.txt"


def check(review):
    """Refuse anything that is not exactly the intended single line."""
    problems = []
    if review != REVIEW:
        problems.append("review text drifted")
    if not 1 <= len(review) <= 200:
        problems.append("outside the 1-200 character gate")
    if len(review) != 154:
        problems.append("expected exactly 154 characters")
    if len(review.encode("utf-8")) != len(review):
        problems.append("review must stay plain ASCII")
    if review.strip() != review:
        problems.append("stray surrounding whitespace")
    if any(ord(c) < 32 or ord(c) == 127 for c in review):
        problems.append("control character present")
    if problems:
        raise SystemExit("entry refused: " + "; ".join(problems))


def emit(review):
    """Write the review plus a trailing newline, creating /output."""
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(review + "\n")


def confirm(review):
    """Read the file back; a single differing byte fails the run."""
    with open(DESTINATION, "rb") as handle:
        on_disk = handle.read()
    expected = (review + "\n").encode("utf-8")
    if on_disk != expected:
        raise SystemExit("read-back mismatch: file is not the review")


def run():
    check(REVIEW)
    emit(REVIEW)
    confirm(REVIEW)
    print(REVIEW)
    print("wrote %d chars to %s" % (len(REVIEW), DESTINATION))


if __name__ == "__main__":
    run()
