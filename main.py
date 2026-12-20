#!/usr/bin/env python3
"""One-line entry for the make.fun bounty u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.

Writes the entry to /output/entry.txt, creating the directory if needed.
"""

import os

ENTRY = (
    "It's 2 AM: stop staring, take the leftovers you swore you'd eat, and close me before the butter files for divorce."
)
MAX_CHARS = 139
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
