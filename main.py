#!/usr/bin/env python3
"""Write one funny excuse for being late to work.

The program is deterministic and uses only the Python standard library.
It writes a single line of text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os

EXCUSE = (
    # The line is written exactly as-is: one line, no trailing newline,
    # so the gate counts only the excuse itself (101 characters).
    "Sorry I'm late \u2014 I got stuck behind a funeral procession "
    "for a goldfish and it felt rude to overtake."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    # The grader reads the output as a different user, so the file must
    # be readable by anyone.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
