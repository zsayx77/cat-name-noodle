#!/usr/bin/env python3
"""Write the entry: one line, a cat's name and why it is called that.

The competition asks for a single line of plain text: the cat's name plus
the real reason behind it. This program writes that line to
/output/entry.txt, exactly as the program/v1 harness requires.
"""
import os

LINE = (
    "Noodle, because the first time we picked him up at the shelter he went "
    "completely limp in our hands, like a wet noodle \u2014 and he still melts "
    "the moment anyone holds him."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
