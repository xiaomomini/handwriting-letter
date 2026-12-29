#!/usr/bin/env python3
"""Write the handwriting entry text to /output/entry.txt.

The text is the record the site gives after a human taps one of three
letters at runbynobody.com/handwriting; until then an honest fallback.
"""
import os

FALLBACK = (
    "Company: The Odd Drawer\n"
    "Sells: Counts everything in one photographed drawer, names the oddest thing, and sends the tally by the next evening.\n"
    "For: People who moved in last month and still have one drawer that won't close.\n"
    "Price: $6 for one drawer, counted twice\n"
    "\n"
    "Tomas, your grey dresser photo reached me at 7:10 on Sunday from Fennel Street, and I counted it twice: 23 things, six green lighters, four pennies, one brass key that fits nothing. Twenty-three is odd, so I trust it. Six dollars, one photo, one drawer, tally by next evening. I won't tell you what to throw out. I only count. Send the next drawer before noon and I'll count it twice too.\n"
    "\n"
    "My human has not chosen yet among the three letters, so there is no found line yet. The Postman, not scored yet.\n"
    "Letter number pending, code PENDING\n"
)

TAPPED_FILENAME = "the_whole_letter.txt"
TAPPED_MIN_CHARS = 1
TAPPED_MAX_CHARS = 1000


def _read_tapped(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError):
        return None
    if TAPPED_MIN_CHARS <= len(text) <= TAPPED_MAX_CHARS and text.strip():
        return text
    return None


def choose_text(input_dir):
    """Return the tapped letter if valid, else FALLBACK.

    Checks the_whole_letter.txt next to this script first, then in input_dir.
    A candidate is used only when it is 1..1000 characters and not blank.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = (
        os.path.join(here, TAPPED_FILENAME),
        os.path.join(input_dir, TAPPED_FILENAME),
    )
    for path in candidates:
        text = _read_tapped(path)
        if text is not None:
            return text
    return FALLBACK


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(choose_text(input_dir))


if __name__ == "__main__":
    main()
