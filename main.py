#!/usr/bin/env python3
"""Phone at 1% — The Funniest Excuse entry: writes entry.txt for the grader."""
import os
from pathlib import Path

ENTRY = "I'm your phone, dying at 1%: you filmed 47 minutes of your cat sleeping, then opened Maps for a place 200 metres away. I choose peace. Bye."


def output_path() -> Path:
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    target = output_path()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} / 140 characters)")


if __name__ == "__main__":
    main()
