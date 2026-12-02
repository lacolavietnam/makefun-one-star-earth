#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth - make.fun entry.

Writes the one-line 1-star review of Planet Earth to /output/entry.txt.
The gate requires UTF-8 text of 1 to 159 characters on a single line.
"""

import os

ENTRY = (
    "One star. A third of my stay is spent unconscious, most of the water "
    "is undrinkable, and gravity has smashed every phone I've ever "
    "dropped. No refunds."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate accepts UTF-8 text of 1 to 159 characters, on one line,
# and not only white space. Fail loudly rather than write an invalid entry.
MAX_CHARS = 159


def check_gate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, gate allows 1-{MAX_CHARS}")


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
