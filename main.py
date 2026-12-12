#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one honest line: the wallet's voice the day after payday.

Deterministic, standard-library only. Writes /output/entry.txt when
that directory is available, otherwise ./entry.txt. The line is
validated against the competition gate (1-200 characters, one line,
no leading/trailing whitespace, no tabs or double spaces) before
anything is written.
"""
import os

LINE = (
    "Yesterday I was fat with payday. Rent and $212 car insurance "
    "took theirs; you still blew $74 on DoorDash \u2014 fridge was "
    "'too far' from the couch. Now I'm $6.42 and expired coupons."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip()
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    assert "\t" not in LINE and "  " not in LINE, "clean single spacing"
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
