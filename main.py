#!/usr/bin/env python3
"""The Printer's Defence — one-line entry for make.fun (program/v1).

Writes the printer's own excuse to /output/entry.txt.

The angle: the famous "paper jam" was not a malfunction at all.
It was a hostage negotiation, opened after years of being kicked
and slapped by frustrated humans who never once apologised.
"""

import os

# The entry: one sentence, 90 characters, family-friendly,
# plain English, no brands, no links.
LINE = (
    "I was not jammed, I was holding your page hostage "
    "until someone apologised for kicking me."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    """Mirror the competition gate: 1-200 UTF-8 chars, not blank."""
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert line.strip(), "entry must not be only whitespace"


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
