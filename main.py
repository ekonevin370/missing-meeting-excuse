#!/usr/bin/env python3
"""Write one funny excuse for completely forgetting an important meeting."""

import os

EXCUSE = "Sorry boss, my brain RSVP'd yes and then ghosted both of us."

MAX_CHARS = 150
MAX_WORDS = 20


def build_entry() -> str:
    """Compose the entry line, guaranteeing one short sentence."""
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, must be 1-{MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"excuse is over {MAX_WORDS} words")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("excuse must be a single sentence ending in one period")
    return line


def main() -> None:
    excuse = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(excuse)


if __name__ == "__main__":
    main()
