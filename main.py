#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line -- the pettiest thing a piece of software has ever
done to a person -- to /output/entry.txt. The sealed gate requires UTF-8
text of 1 to 140 characters, not only white space.
"""

import os

LINE = "The spellchecker underlined my own name in red, then suggested I spell it differently."


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 140) or not text.strip():
        raise SystemExit("entry line fails the 1-140 character gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
