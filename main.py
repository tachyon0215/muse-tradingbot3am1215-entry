#!/usr/bin/env python3
"""Funniest 3 AM Trading Bot Status Line - make.fun entry (program/v1).

Writes the selected one-line status update to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output). Standard library only,
deterministic, no network.
"""

import os
import sys

TEXT = "3:00 AM status: portfolio down 8%, confidence up 400%. I bought the dip 6 times. There is no floor. Please send more floor."

MAX_CHARS = 140  # gate cap for entry.txt, trailing newline included


def validate(text):
    """Gate: UTF-8 text of 1 to 140 characters, not whitespace-only,
    and a single line, so a bad edit fails locally instead of at the gate."""
    if not text.strip():
        raise ValueError("entry is whitespace-only")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) + 1 > MAX_CHARS:  # +1 for the trailing newline written below
        raise ValueError(f"entry is {len(text) + 1} characters, over the {MAX_CHARS} gate cap")
    text.encode("utf-8")
    return True


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    print(f"wrote {path} ({len(TEXT) + 1} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
