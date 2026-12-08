#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. Deterministic, standard library only: the line is a
fixed string, with no randomness, no time, no network and no input.
"""

import os

LINE = (
    "Finish one small thing today \u2014 a made bed, a sent email "
    "\u2014 and let that small done thing be your first proof."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file holds exactly the one sentence,
    # so its character count is the sentence's, inside the 1-120 gate.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
