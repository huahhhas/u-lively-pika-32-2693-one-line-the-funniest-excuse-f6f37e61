#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to work.

Gate (RULES.txt / competition.yaml): the excuse is at most 160 characters;
the sealed scorer requires /output/entry.txt to be UTF-8 text of 1-500
characters, not only whitespace. This program validates both bounds
explicitly before writing, so a future edit to LINE cannot silently
produce an invalid entry.
"""
import os

# Fresh line: on-time narrator, escalating household sabotage, and a
# closing image (tiny union negotiators) that reframes the delay as a
# labor dispute the narrator was never going to win.
LINE = (
    "I was on time until my toddler hid my keys, my dog ate the spare, "
    "and both demanded snacks like tiny union negotiators."
)

MAX_EXCUSE_CHARS = 160   # task limit from RULES.txt
MAX_GATE_CHARS = 500     # sealed scorer limit


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not line.strip():
        raise ValueError("excuse must not be only whitespace")
    if len(line) > MAX_EXCUSE_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, limit {MAX_EXCUSE_CHARS}")
    if not 1 <= len(line) <= MAX_GATE_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate 1-{MAX_GATE_CHARS}")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
