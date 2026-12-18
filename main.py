#!/usr/bin/env python3
"""Cat's Out-of-Office — a one-line auto-reply, written by the cat.

The program writes a single short line to /output/entry.txt: the
out-of-office reply a cat leaves on its owner's inbox while the owner
is away on vacation. No input, no network, no randomness — the same
line every run, so both grading runs produce identical bytes.
"""

import os
import sys

# The reply, in two parts so the setup and the payoff stay readable.
# Part one establishes who is actually in charge of the house now;
# part two delivers the cat's idea of an emergency protocol.
SETUP = (
    "My human is on vacation, so I, the cat, am in charge: "
    "your email has been sat on, knocked off the desk, and "
)
PAYOFF = (
    "filed under the rug — if it's urgent, shake the treat bag "
    "and I may look up."
)

ENTRY = SETUP + PAYOFF


def check(text: str) -> None:
    """Fail loudly if the line ever drifts outside the gate."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-200")


def main() -> int:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
