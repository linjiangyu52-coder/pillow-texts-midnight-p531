"""Your Pillow Texts You at Midnight — entry program.

The competition asks for one short funny line: the midnight text a
pillow would send the person sleeping on it, at most 140 characters
and ending with a period. This program validates that line against
the gate (UTF-8 text, 1-140 characters, not only white space) and
writes it to /output/entry.txt, falling back to ./entry.txt beside
this file when /output does not exist (local checks).

The angle: a pillow is the only witness to the 2 a.m. rehearsals —
the argument practised into it, over and over, the night before.
After thirty-one run-throughs it stops being furniture and starts
being an unpaid scene partner, and at midnight it finally invoices.
"""

import os
import sys

TITLE = "Thirty-One Rehearsals In"

LINE = (
    "You've rehearsed tomorrow's argument into me 31 times; "
    "either say it tomorrow or start paying me as your scene partner."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    """Raise ValueError unless the line passes the competition gate."""
    if not line.strip():
        raise ValueError("entry is only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    if not line.endswith("."):
        raise ValueError("entry must finish with a period")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def output_path() -> str:
    out_dir = "/output" if os.path.isdir("/output") else "."
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"{TITLE}: wrote {len(LINE)} chars to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
