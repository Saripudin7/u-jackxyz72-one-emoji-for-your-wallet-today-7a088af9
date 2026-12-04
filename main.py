#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to entry.txt: the pouring-liquid emoji (U+1FAD7).

Why this emoji: a wallet squeezed down to its very last drop. Today the
wallet holds barely enough gas to keep hunting free mints, so every last
drop is being poured out. No words, no numbers, no second emoji -- just
the last drop leaving the glass.
"""

import os
import unicodedata

# U+1FAD7 POURING LIQUID: the last drop being squeezed out of the wallet.
EMOJI = "\U0001fad7"


def validate(text: str) -> None:
    """Guard: the entry must be exactly one single emoji and nothing else."""
    if len(text) != 1:
        raise ValueError("entry must be exactly one character, got %d" % len(text))
    if text.isspace():
        raise ValueError("entry must not be whitespace")
    if not unicodedata.category(text).startswith("S"):
        raise ValueError("entry must be a symbol (emoji), got category %s"
                         % unicodedata.category(text))


def main() -> None:
    validate(EMOJI)
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Re-read and re-validate what was actually written.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    validate(written)
    if written != EMOJI:
        raise ValueError("written entry does not match the chosen emoji")


if __name__ == "__main__":
    main()
