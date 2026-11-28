#!/usr/bin/env python3
"""The office printer answers back, in one line.

The file written out holds exactly that line and nothing else:
no trailing newline, no extra sentence, just the comeback.
"""

from pathlib import Path
import os

COMEBACK = "You thumped me for one jam, so I reprinted your report in the wrong order and filed the original under 'User Error.'"


def write_entry():
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(COMEBACK, encoding="utf-8")
    except OSError:
        destination = Path("output") / "entry.txt"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(COMEBACK, encoding="utf-8")
    print(f"Wrote {len(COMEBACK)} characters to {destination}")


if __name__ == "__main__":
    write_entry()
