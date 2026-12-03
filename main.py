#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — entry program.

Writes exactly one sentence, a one-star store review of adult life,
to /output/entry.txt.
"""

import os

ENTRY = "One star: I paid $200 for a dentist to say 'floss more', then flossed twice — both times in his car park."

def main():
    # RULES: plain text on a single line, no line breaks — so no trailing
    # newline either; the file holds exactly the one review sentence.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
