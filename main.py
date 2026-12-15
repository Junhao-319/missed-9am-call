"""Balcony lock-out: the excuse for the missed 9 AM call.

The joke is helplessness, not drama: coffee in hand, a latch that
clicks shut behind you, and a cat that treats the whole emergency
as entertainment. Nothing about alarms, traffic or oversleeping.
"""

import os

LIMIT = 120
LINE = (
    "Sorry I missed the 9 AM call — I took my coffee onto the balcony, "
    "the latch clicked, and my cat just watched."
)


def check(line):
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    if len(line) > LIMIT:
        raise ValueError(f"excuse is {len(line)} chars, limit is {LIMIT}")
    if "\n" in line:
        raise ValueError("the excuse must stay on one line")
    return line


def destination():
    # ENTRY_OUT exists so the line can be proof-read locally;
    # grading always reads the default path.
    return os.environ.get("ENTRY_OUT", "/output/entry.txt")


def main():
    text = check(LINE)
    path = destination()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
