#!/usr/bin/env python3
"""Validator for the smart fridge group-chat line.

The sentence must nail the premise (2 AM, fourth door
opening), carry one specific leftover, and land its
punchline in the final words, inside 180 chars."""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 180
REQUIRED = ('2 AM',
            'fourth opening',
            'leftover pasta')


def audit(text: str) -> list[str]:
    problems = []
    if not 1 <= len(text) <= CAP:
        problems.append(f"{len(text)} chars, cap is {CAP}")
    for phrase in REQUIRED:
        if phrase not in text:
            problems.append(f"required beat missing: {phrase}")
    problems.extend(polish(text))
    return problems


def polish(text: str) -> list[str]:
    """Second pass: order, shape and closing beat."""
    notes = []
    if not (text.index('fourth opening') < text.index('leftover pasta')):
        notes.append('premise first, punchline last')
    if not (text.count('.') == 1):
        notes.append('one sentence')
    if not (text.rstrip().endswith('leftover pasta.')):
        notes.append('ends on the exhibit')
    return notes


def main() -> int:
    text = ENTRY.read_text(encoding="utf-8")
    problems = audit(text)
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(text, encoding="utf-8")
    if (OUT / "entry.txt").read_bytes() != ENTRY.read_bytes():
        raise SystemExit("round-trip check failed: output bytes differ")
    print(f"OK: {len(text)} chars -> {OUT / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
