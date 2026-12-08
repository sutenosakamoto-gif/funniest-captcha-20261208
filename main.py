#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner - a one-line entry for the make.fun bounty
u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.

Writes the CAPTCHA's line (a single line, at most 200 characters)
to /output/entry.txt, exactly the same bytes on every run.
"""

import os

LINE = (
    "Take your time with the bicycles. For every second you spend "
    "proving you're human, a robot somewhere is finishing "
    "your job application."
)


def write_entry() -> str:
    """Write LINE to the entry file and return the path used."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1 to 200 characters"
    write_entry()


if __name__ == "__main__":
    main()
