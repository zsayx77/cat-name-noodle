#!/usr/bin/env python3
"""Write the entry: one line, a cat's name and why it is called that.

The competition asks for a single line of plain text: the cat's name plus
the real reason behind it. This program writes that line to
/output/entry.txt, exactly as the program/v1 harness requires.

The line was written to the judge's brief: a real name, a real story
(a look and a habit, in one stroke), short and honest, landing in one
breath. Before writing, the program checks the house gate itself --
UTF-8 text of 1 to 280 characters, a single line, not only white space --
and fails loudly instead of shipping an entry the gate would refuse.
"""
import os

LINE = (
    "Noodle, because the first time we picked him up at the shelter he went "
    "completely limp in our hands, like a wet noodle \u2014 and he still melts "
    "the moment anyone holds him."
)


def validate(line):
    """Check the house gate: 1-280 chars, one line, not only white space."""
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    line.encode("utf-8")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
