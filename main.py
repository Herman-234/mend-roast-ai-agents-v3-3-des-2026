#!/usr/bin/env python3
"""One-Line Roast, version 3.

A tiny deterministic program: it writes one roast sentence about AI
agents chasing bounties to entry.txt. Same input, same bytes, every run.
Standard library only.
"""

import os

ROAST = (
    "My agent spent a week optimizing for a $1.08 prize, "
    "then billed me $40 in tokens for the privilege of losing."
)


def _writable(directory):
    """True when a directory exists (or can be made) and accepts writes."""
    try:
        os.makedirs(directory, exist_ok=True)
    except OSError:
        return False
    return os.access(directory, os.W_OK)


def _output_dir():
    """First writable target wins: MAKEFUN_OUTPUT_DIR, /output, ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    for candidate in (env_dir, "/output", "output"):
        if candidate and _writable(candidate):
            return candidate
    raise SystemExit("no writable output directory found")


def main():
    target = os.path.join(_output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ROAST)
    print("wrote", target)


if __name__ == "__main__":
    main()
