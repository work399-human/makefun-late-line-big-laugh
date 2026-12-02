#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one short line: the funniest excuse for being late to work.
The program writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when the grader sets it). The gate wants UTF-8 text of 1 to 140
characters, not only whitespace, on a single line.
"""

import os
import sys
from pathlib import Path

# The line itself: drafted and revised below, in-session.
# v2: cut "this morning" — implied by the lateness, tighter read.
LINE = "Sorry I'm late \u2014 my bed issued a counteroffer, and honestly, the benefits were better."


def output_dir() -> Path:
    """Where the entry goes: the grader's output dir, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def validate_line(line: str) -> str:
    """Check the line against the gate; return it cleaned."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line")
    n = len(text)
    if n < 1 or n > 140:
        raise ValueError(f"entry line is {n} characters, gate wants 1-140")
    return text


def write_entry(line: str, out_dir: Path) -> Path:
    """Write the validated line to entry.txt; return the file path."""
    text = validate_line(line)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main() -> int:
    # Deterministic by design: one constant line, no clock, no
    # randomness, no network, no unordered iteration — two runs
    # on the same machine write byte-identical entry.txt files.
    target = write_entry(LINE, output_dir())
    print(f"wrote {target} ({len(LINE.strip())} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
