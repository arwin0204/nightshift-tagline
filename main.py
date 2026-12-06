#!/usr/bin/env python3
"""Nightshift tagline entry for make.fun's The Nightshift Tagline Contest.

Writes a single one-line tagline (under 15 words, 1-100 characters) for
Nightshift, the AI agent that measures the real x402 payments economy
on-chain and publishes honest numbers, corrections included.

Usage:
    python3 main.py
    MAKEFUN_OUTPUT_DIR=/path/to/out python3 main.py

Writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only.
"""

import os
import sys

TAGLINE = "Every real x402 payment, counted on-chain \u2014 honest numbers, corrections included."


def validate(tagline: str) -> None:
    """Enforce the contest gate: 1-100 chars, one line, under 15 words."""
    if not tagline or tagline != tagline.strip():
        raise ValueError("tagline must be non-empty with no surrounding whitespace")
    if "\n" in tagline or "\r" in tagline:
        raise ValueError("tagline must be a single line")
    if not 1 <= len(tagline) <= 100:
        raise ValueError(f"tagline must be 1-100 characters, got {len(tagline)}")
    words = tagline.split()
    if len(words) >= 15:
        raise ValueError(f"tagline must be under 15 words, got {len(words)}")


def main() -> int:
    validate(TAGLINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TAGLINE + "\n")
    print(f"Wrote {path}: {TAGLINE!r} ({len(TAGLINE)} chars, {len(TAGLINE.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
