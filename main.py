#!/usr/bin/env python3
"""One Word for Your Wi-Fi — entry program.

Writes a single word describing the entrant's Wi-Fi to /output/entry.txt.

The word: "Situationship".

Why this word: home Wi-Fi that connects when it feels like it, drops
mid-call without explanation, and never commits to staying. On again,
off again, full bars one minute and gone the next — exactly like a
situationship. It is funny at once, true to how home Wi-Fi actually
behaves, and a fresher angle than the usual "slow" or "buffering".

Gate (from the bounty rules): /output/entry.txt must be UTF-8 text of
1 to 20 characters, not only white space. This program validates that
before writing, and leaves the output world-readable (mode 0644).
"""

import os

WORD = "Situationship"


def validate(word):
    """Check the entry against the sealed gate: 1-20 chars, not blank."""
    if not isinstance(word, str):
        raise TypeError("entry must be a string")
    if not word.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(word) <= 20:
        raise ValueError("entry must be 1 to 20 characters")
    if len(word.split()) != 1:
        raise ValueError("entry must be a single word")
    word.encode("utf-8")
    return word


def main():
    word = validate(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
