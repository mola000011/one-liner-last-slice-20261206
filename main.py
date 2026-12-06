"""Last Slice, One Line - entry program.

Writes the one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only; no network, no reads outside this repository.
"""

import os
import sys

LINE = (
    "Three hours staring at this box ceiling while everyone "
    "pretends they're full \u2014 take me, or admit you're "
    "scared of commitment."
)


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print("entry line must be 1-140 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
