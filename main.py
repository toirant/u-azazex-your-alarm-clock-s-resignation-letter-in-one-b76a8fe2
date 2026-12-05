#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Entry for the make.fun bounty
u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.

The program writes a single line - an alarm clock's resignation letter
to the owner who keeps hitting snooze - to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set). The line is fixed and
deterministic: it is the letter itself, embedded here, so every run
produces the same bytes.

The letter: a grievance (1,642 snoozes), a last day (effective 5 a.m.
Monday) and a handover note (duties pass to the sun), written in the
clock's own voice, taking its job entirely seriously.
"""

import os
import sys

# The resignation letter, exactly as submitted (139 characters).
LETTER = (
    "I hereby resign, effective 5 a.m. Monday: after 1,642 snoozes I am "
    "handing my duties to the sun, which at least rises when it says it will."
)

MAX_CHARS = 199


def gate_ok(text: str) -> bool:
    """The bounty gate: UTF-8 text of 1 to 199 characters, not only whitespace."""
    return 1 <= len(text) <= MAX_CHARS and bool(text.strip())


def main() -> int:
    if not gate_ok(LETTER):
        print(f"entry is {len(LETTER)} chars, outside the 1-{MAX_CHARS} gate",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)

    # Read it back and confirm the file on disk is exactly the letter.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LETTER or not gate_ok(written):
        print("verification failed: entry.txt does not match the letter",
              file=sys.stderr)
        return 1
    print(f"wrote {len(written)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
