#!/usr/bin/env python3
"""Entry: Mom Just Learned to Text: The One-Liner.

A tiny program that writes one original one-line joke to the output file.
"""
import os

LINE = (
    "Mom found autocorrect and now every OK comes out as 'OK, but have you "
    "eaten?' Honestly, I am not complaining."
)

OUTPUT_FILE = "entry.txt"


def is_single_line():
    """The entry must be exactly one line, with no embedded newlines."""
    return "\n" not in compose_line()


def compose_line():
    """Return the finished line, trimmed of stray whitespace."""
    return LINE.strip()


def char_count():
    """Character length of the delivered line, for the 120-char cap."""
    return len(compose_line())


def main():
    assert 1 <= char_count() <= 120, "line must be 1..120 characters"
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as fh:
        fh.write(compose_line() + "\n")


if __name__ == "__main__":
    main()
