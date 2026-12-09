#!/usr/bin/env python3
"""Entry for make.fun: The Funniest Thing Your Phone Would Say.

Writes a single line, spoken in the phone's own voice, to
/output/entry.txt. The sealed gate requires UTF-8 text of 1 to 200
characters that is not only whitespace, so the line is checked
against that gate here before anything is written.
"""

import os

ENTRY = (
    "You charge me all night and still leave the house at 47%. "
    "I'm not your phone, I'm your situationship."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_gate(text: str) -> None:
    """Fail loudly instead of shipping an entry the gate would refuse."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_DIR, 0o755)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
