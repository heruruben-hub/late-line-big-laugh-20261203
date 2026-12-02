#!/usr/bin/env python3
"""Late Line, Big Laugh — one-line excuse for being late to work."""

import os
from pathlib import Path

ENTRY = "Sorry I'm late: I followed my dreams and they took the scenic route to work."


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"ENTRY must be 1-140 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    if "#" in ENTRY:
        raise ValueError("ENTRY must not contain a hashtag")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
