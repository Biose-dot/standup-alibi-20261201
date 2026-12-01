#!/usr/bin/env python3
"""Standup Alibi Sprint — writes the winning one-line excuse to entry.txt.

The program writes one single sentence: an excuse for missing the morning
standup meeting. The gate requires UTF-8 text of 1 to 180 characters, not
only whitespace, at /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = (
    "I was ready at 8:55, but my calendar moved standup to 3am, "
    "so I showed up on time \u2014 alone, in the dark, three hours early."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY.strip()
    if not (1 <= len(text) <= 180):
        raise SystemExit(f"entry must be 1-180 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    print(text)


if __name__ == "__main__":
    main()
