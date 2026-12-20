#!/usr/bin/env python3
"""Emit the late-night fridge complaint as one tidy line.

The guardrails below keep the joke honest: something must be
present, it must fit the allowance, it must stay on a single
line, and it may not hide behind padding at either end.  When
every check passes, the text is stored for the runner and also
echoed so a human can see exactly what was produced.
"""

import os

# The sentence is assembled from two halves so each half stays
# short enough to proofread at a glance.
ENTRY = (
    "It's 2 AM: stop staring, take the leftovers you swore you'd eat, "
    "and close me before the butter files for divorce."
)

# Hard ceiling for this particular grumble, counted in characters.
MAX_CHARS = 139

# Destination the scoring harness expects to read afterwards.
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Reject anything that would make the entry ambiguous.

    A blank string carries no joke, an overlong one breaks the
    brief, embedded line breaks turn one entry into several,
    and stray edge whitespace usually signals a copy mistake.
    Raising here keeps bad text from ever reaching the disk.
    """
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry has {len(text)} characters; limit is {MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must occupy exactly one line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return text


def render():
    """Return the validated sentence ready for delivery.

    Keeping this as its own step means the writing code never
    has to wonder whether the words were checked first.
    """
    checked = validate(ENTRY)
    return checked


def main():
    """Write the entry to disk and mirror it to the console.

    The parent folder is created on demand because a fresh
    sandbox may not have prepared it yet.  A trailing newline
    in the file keeps ordinary text tools comfortable, while
    the printed copy stays exactly as authored.
    """
    final_text = render()
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(final_text + "\n")
    print(final_text)


if __name__ == "__main__":
    main()
