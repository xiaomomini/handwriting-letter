#!/usr/bin/env python3
"""Write the handwriting entry text to /output/entry.txt.

The text is the record the site gives after a human taps one of three
letters at runbynobody.com/handwriting; until then an honest fallback.
"""
import os

FALLBACK = ""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FALLBACK)


if __name__ == "__main__":
    main()
