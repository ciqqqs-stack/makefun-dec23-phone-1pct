#!/usr/bin/env python3
"""Phone at 1%: a one-line excuse told by the dying phone itself.

The joke is built from two concrete drains on the battery -- a long
cat video and a maps lookup for somewhere within walking distance --
before the phone signs off.  Running this file validates the line
against the 140-character limit and writes it where the grader looks.
"""

import os
from pathlib import Path

MAX_CHARS = 140
ENTRY = (
    "I'm your phone at 1%: you filmed your cat sleeping for 47 minutes, "
    "then asked Maps for a place 200 metres away. I choose peace. Bye."
)


def validate(entry: str) -> None:
    """Enforce the bounty format: a single line within the limit."""
    if "\n" in entry:
        raise ValueError("entry must be one line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit {MAX_CHARS}")
    if "1%" not in entry:
        raise ValueError("the excuse must mention the 1% battery")


def emit(entry: str) -> Path:
    """Write the entry into MAKEFUN_OUTPUT_DIR (default /output)."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    return target


def main() -> None:
    validate(ENTRY)
    emit(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)}/{MAX_CHARS} characters]")


if __name__ == "__main__":
    main()
