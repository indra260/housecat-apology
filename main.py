#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-line apology to /output/entry.txt.

The line is a single sentence, written from the housecat's point of view:
an apology for knocking a full cup of coffee onto a keyboard, with no
genuine regret anywhere in it. The cat takes no blame at all — the human
parked the cup beside the keyboard — offers no repair, and treats the
spill as a favour (a complimentary soak, courtesy of gravity), landing
the joke in the last few words.

Pure Python standard library, fully deterministic: the same bytes on
every run.
"""

import os

ENTRY = (
    "I apologise for the coffee on your keyboard, but you parked a full "
    "cup beside my favourite heated bed, so consider this a complimentary "
    "soak, courtesy of gravity."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
