#!/usr/bin/env python3
"""How to make Madam Moiselle perfume, in one line.

Writes the entry line to /output/entry.txt so the bounty runner can
read it back byte-for-byte.
"""

import os

def entry_text():
    """Return the one-line perfume recipe entry."""
    return (
        "30ml perfumer's alcohol: top 6 bergamot, 4 mandarin, 3 orange "
        "blossom; heart 5 Turkish rose, 4 jasmine, 3 ylang-ylang, 2 mimosa; "
        "base 4 patchouli, 3 vetiver, 2 tonka, 2 opoponax, 3 musk, 2 "
        "vanilla. Macerate 4 wks dark, shake, filter, rest 48h. "
        "Patch-test; don't ingest; no flame."
    )


OUT_PATH = "/output/entry.txt"


def main():
    text = entry_text()
    if not text or len(text) > 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(OUT_PATH, 0o644)
    print(f"wrote {len(text)} chars to {OUT_PATH}")


if __name__ == "__main__":
    main()
