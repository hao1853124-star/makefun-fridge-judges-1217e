#!/usr/bin/env python3
"""Ship the smart fridge's group-chat verdict.

Reads the sentence kept beside this script, checks the
2 AM fourth-opening premise and the leftover punchline,
then copies the one sentence to the output folder.
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MESSAGE = ROOT / "entry.txt"
DEST = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LIMIT = 180
MUST_SAY = ("2 AM", "fourth opening", "leftover pasta")


def check(message):
    """Collect every way the message could miss the brief."""
    faults = []
    if not message.strip():
        faults.append("message is empty")
    if len(message) > LIMIT:
        faults.append(f"line runs {len(message)} chars, limit {LIMIT}")
    for phrase in MUST_SAY:
        if phrase not in message:
            faults.append(f"missing beat: {phrase}")
    faults.extend(second_look(message))
    return faults


def second_look(message):
    """Polish pass: premise up front, exhibit at the end."""
    faults = []
    if message.find("fourth opening") > message.find("leftover pasta"):
        faults.append("set the scene before the punchline")
    if message.count(".") != 1:
        faults.append("one sentence for the group chat")
    if not message.rstrip().endswith("leftover pasta."):
        faults.append("close on the gallery exhibit")
    if "hopeful stare" not in message:
        faults.append("keep the hopeful stare detail")
    return faults


def run():
    message = MESSAGE.read_text(encoding="utf-8")
    faults = check(message)
    if faults:
        raise SystemExit("message refused: " + "; ".join(faults))
    DEST.mkdir(parents=True, exist_ok=True)
    target = DEST / "entry.txt"
    target.write_text(message, encoding="utf-8")
    if target.read_bytes() != MESSAGE.read_bytes():
        raise SystemExit("copy differs from the message on disk")
    print(f"fridge verdict ready: {len(message)} chars at {target}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
