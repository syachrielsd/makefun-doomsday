#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun's "The End Is Nigh" bounty.

Writes one line to /output/entry.txt: the day the world ends, with a short
funny reason. Stdlib only. No network, no input files, no secrets.
"""

import os
import sys

ENTRY = (
    'The world ends November 11, 2027, because at 11:11 all 8 billion of us '
    'wish for an end to war at once and the genie mishears it as '
    '"end everything".'
)


def output_dir() -> str:
    """Resolve the output directory without touching the working directory."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output"


def self_check(text: str) -> None:
    """Gate: UTF-8 text, 1-200 chars, not only whitespace, single line."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} chars, over the 200 cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(c) < 0x20 for c in text):
        raise ValueError("entry contains control characters")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    self_check(ENTRY)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.replace(tmp, target)
    # Verify what actually landed on disk, byte for byte, as UTF-8 text.
    with open(target, "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    if written.rstrip("\n") != ENTRY:
        raise ValueError("written entry does not match the intended line")
    self_check(written.rstrip("\n"))
    print(f"wrote {target} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
