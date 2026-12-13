#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins.

Writes one single-sentence review of being human, closing with a
star rating, to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os
from pathlib import Path

TEXT = (
    "cried in my car outside Trader Joe's at 6:40, groceries "
    "melting in the back, still had to floss before bed, 2/5 stars."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters.
# Brief: a single sentence, 25 words or fewer, closing with a rating.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 180
MAX_WORDS = 25


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry must be {MAX_WORDS} words or fewer")
    if not text.endswith("stars."):
        raise ValueError("entry must close with a star rating")
    rating = text.rsplit(",", 1)[-1].strip().removesuffix(" stars.")
    numerator, _, denominator = rating.partition("/")
    if not (numerator.isdigit() and denominator.isdigit()):
        raise ValueError("star rating must look like 2/5")
    if not 0 <= int(numerator) <= int(denominator) or int(denominator) == 0:
        raise ValueError("star rating must be within its scale")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
