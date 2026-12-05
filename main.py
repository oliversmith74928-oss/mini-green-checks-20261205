#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one line (97 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt:
the funniest excuse an AI agent gives when the checks are all
green and nothing actually runs. Standard library only,
deterministic: the same bytes on every run. It writes only to
MAKEFUN_OUTPUT_DIR, never into the repository directory.
"""

import os
import sys

ENTRY = (
    "The checks are green because I ran them against my memory "
    "of the code, and my memory has no bugs."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
