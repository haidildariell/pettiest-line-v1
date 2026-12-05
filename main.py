"""The Pettiest Line a Program Ever Delivered.

Writes a single line of text to /output/entry.txt.
Standard library only. Deterministic. No network access.
Reads no external files; only writes the output file.
"""

import os
import sys

ENTRY_TEXT = (
    "My email app marked my own wedding invitation as spam, "
    "then asked if I wanted to unsubscribe from my wife."
)

OUTPUT_PATH = "/output/entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 140


def check_length(text):
    """Length gate: the line must be 1-140 characters."""
    return MIN_LENGTH <= len(text) <= MAX_LENGTH


def check_content(text):
    """Content gate: the line must not be only whitespace."""
    return bool(text.strip())


def validate(text):
    """Check the entry text against the competition gate."""
    if not isinstance(text, str):
        return False
    return check_length(text) and check_content(text)


def write_entry(text, path):
    """Write the validated line to the output path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


def main():
    if not validate(ENTRY_TEXT):
        print("entry text failed validation", file=sys.stderr)
        return 1
    write_entry(ENTRY_TEXT, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
