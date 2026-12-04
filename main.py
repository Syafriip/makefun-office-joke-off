#!/usr/bin/env python3
"""make.fun entry: The One-Sentence Office Joke-Off

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: no network, no clock, no randomness.
"""
import os

LINE = 'My boss loves meetings so much that he scheduled one to talk about why we have so many meetings.'
LIMIT = 199


def main() -> None:
    text = LINE.strip()
    assert 0 < len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"entry.txt: {len(text)} chars")


if __name__ == "__main__":
    main()
