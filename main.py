#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes a single brutally honest sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is the winner of a 24-candidate pairwise elimination tournament:
it states one truth about everyday life on the internet, in one sentence,
with the punch carried by the opening denial.
"""

import os
import sys

ENTRY = "You don't scroll from boredom, you scroll to avoid thinking."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
