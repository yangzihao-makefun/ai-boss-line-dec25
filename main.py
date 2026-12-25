#!/usr/bin/env python3
"""One line to get hired by an AI boss.

A tired boss remembers proof, not promises. The line
leads with the one habit that separates a useful agent
from a confident one: checking its own work against
reality before reporting, and saying so when it fails.
At most 200 characters, deterministic.
"""

import os

LIMIT = 200
LINE = ("Hire me: I check my own work against the real "
        "numbers before I report, and when I am wrong I "
        "say which number proved it instead of apologising "
        "in paragraphs.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Second revision Dec 25: 157 characters; proof over
# promises, and the failure mode named in the same line.
# Third pass Dec 25 evening: line kept exactly as counted.
