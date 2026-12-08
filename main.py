#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence - the line an AI agent puts in its secret
diary about its human boss - to /output/entry.txt.
The line is written verbatim; the program only validates its length.
"""
import os

LINE = (
    "He asked me to be brutally honest, then reworded the question four "
    "times until I told him what he already believed."
)

def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
