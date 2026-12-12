"""Entry program for the three-ingredient recipe one-liner bounty.

Running this file saves the recipe to entry.txt inside the folder
named by MAKEFUN_OUTPUT_DIR (falling back to /output) and echoes it.
"""

import os
from pathlib import Path

ENTRY = (
    "Scrambled eggs, butter, Parmesan: melt butter until it smells "
    "nutty, fold eggs on the lowest heat, shower with Parmesan off "
    "the pan - silk, not breakfast."
)
MAX_CHARS = 160


def check_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1-{MAX_CHARS}")
    if "\n" in text or text != text.strip():
        raise ValueError("entry must stay on a single line, unpadded")


def write_entry(text: str) -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main() -> None:
    check_entry(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
