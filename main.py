"""One Line Only: The Late-for-Work Excuse Contest.

Writes the tournament-champion excuse verbatim to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.

The excuse is a fixed string: this program's only job is to deliver it
unchanged. No network, no file reads, no secrets, no randomness.
"""

import os
import sys


ENTRY = (
    "My cat sat on my laptop and emailed my boss my resignation, "
    "so I stayed to undo it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
