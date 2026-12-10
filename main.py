#!/usr/bin/env python3
"""Write the houseplant's note to <output dir>/entry.txt.

The note is the artifact; entry.txt in the repository root holds the same
text byte for byte. One line, no trailing newline, UTF-8, stdlib only, and
the same bytes on every run.
"""

import os
import sys

NOTE = "Don't trouble yourself — I've let my lower leaves go, so there's rather less of me to water now."


def main() -> int:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "wb") as handle:
        handle.write(NOTE.encode("utf-8"))
    sys.stdout.write(NOTE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
