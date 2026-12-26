#!/usr/bin/env python3
"""Write the one-line battery excuse to /output/entry.txt.

94 characters, inside the 140-character gate. The setup names a
concrete mechanism (the flashlight spent hunting for the charger);
the turn reframes dying as quitting, in the battery's pleading
voice. Candidate scoring is recorded in SELECTION.md.
"""

import os

LINE = "I didn't die at 12%; I quit when you used my flashlight to find the charger I was begging for."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "outside the 1-140 character gate"
    assert "\n" not in LINE, "must stay one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
