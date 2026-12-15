"""Entry for make.fun bounty: Missed the 9 AM Call?

Writes the entry text to /output/entry.txt (UTF-8, 1-120 characters).
ENTRY_OUT overrides the path for local testing only.
"""

import os

ENTRY = (
    "Sorry I missed the 9 AM call — I took my coffee onto the balcony, "
    "the latch clicked, and my cat just watched."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
