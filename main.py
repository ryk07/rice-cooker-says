#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — entry program.

Writes a single line (1-140 characters): the rice cooker's long-held
confession to the owner who measures water with one finger, into
/output/entry.txt, per RULES.txt.
"""

import os

LINE = (
    "Eleven years I've turned your one-finger water guess into perfect "
    "rice — tonight, for once, I'm keeping the crispy bottom for myself."
)


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"line is {len(line)} characters, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    out_path = os.path.join("/output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
