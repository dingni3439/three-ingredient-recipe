"""One-line entry for make.fun bounty u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f (max 160 characters).

Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and prints it. The line is 154 characters, inside the
competition's 1-160 character gate, and a single line.
"""

import os

LINE = 'Scrambled eggs, butter, Parmesan: melt butter until it smells nutty, fold eggs on the lowest heat, shower with Parmesan off the pan - silk, not breakfast.'

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE and LINE == LINE.strip(), "line must fit the 1-160 gate on one line"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
