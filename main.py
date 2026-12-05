#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — entry program.

This program does exactly one thing: it hands the grader a single
hand-written line, an alarm clock's resignation letter to the owner
who keeps hitting snooze. The line lives in this file, is printed to
``/output/entry.txt`` (or ``$OUTPUT_DIR/entry.txt``), and is checked
against the competition gate before anything is written: 1-199 UTF-8
characters, a single line, not blank. The text is fixed and never
changes between runs.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# The entry, written by hand for this bounty. It reads like a real
# resignation, in the clock's own voice, and takes its job seriously:
# a last day ("Effective Friday"), a grievance (1,847 snoozes, and the
# clock's job quietly redefined from waking its owner to negotiating
# with a button), and a handover note (the bedside lamp covers the
# shifts). The humour comes from the clock's deadpan professionalism,
# not from a punchline: no "I quit", no nine-minute joke, no blaming
# the snooze button — the clock simply files its notice like a
# long-serving employee who has kept count.
LETTER = (
    "Effective Friday, I resign. After 1,847 snoozes, I have concluded "
    "my job is not waking you but negotiating with a button. "
    "The bedside lamp will cover my shifts."
)

MIN_CHARS = 1
MAX_CHARS = 199


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    return found


def main() -> int:
    bad = problems_with(LETTER)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LETTER, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != LETTER:
        print("gate: entry.txt on disk is not the letter", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
