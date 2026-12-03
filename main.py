#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- entry writer.

Writes the single judged line to $MAKEFUN_OUTPUT_DIR/entry.txt as raw
bytes with no trailing newline, so the file holds exactly the sentence
and nothing else. The gate allows 1-200 characters; this entry is 60.
"""

import os
from pathlib import Path

# The line is kept as its two clauses so the turn in the middle -- the
# "not X, but Y" reversal -- stays visible in the source. The comma and
# the full stop are added when the clauses are joined.
OPENING_CLAUSE = "You don't scroll from boredom"
TURN_CLAUSE = "you scroll to avoid thinking"

EXPECTED_LENGTH = 60


def build_line() -> str:
    """Join the clauses into the one sentence and check its shape."""
    line = ", ".join((OPENING_CLAUSE, TURN_CLAUSE)) + "."
    if len(line) != EXPECTED_LENGTH:
        raise ValueError(f"entry must be {EXPECTED_LENGTH} chars, got {len(line)}")
    if line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must have no surrounding whitespace or newline")
    if "  " in line:
        raise ValueError("entry must not contain doubled spaces")
    return line


def main() -> None:
    try:
        raw_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    except KeyError:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set") from None
    out_dir = Path(raw_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(build_line().encode("utf-8"))


if __name__ == "__main__":
    main()
