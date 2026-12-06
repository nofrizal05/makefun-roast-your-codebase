#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest roast of a messy codebase to
/output/entry.txt. Python 3.13 standard library only.
"""

import os

ROAST = (
    "utils.py is a 2,000-line god file, the tests haven't passed "
    "since 2021, and final_v2_FINAL_REAL.py is somehow still not final."
)


def main() -> None:
    # Competition gate: /output/entry.txt must be UTF-8 text of 1-180
    # characters, not only white space. Normalise and enforce it here so
    # the entry can never fail the gate on a stray trailing space or
    # newline.
    text = ROAST.rstrip()
    if not 1 <= len(text) <= 180:
        raise ValueError(
            f"roast must be 1-180 characters, got {len(text)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
