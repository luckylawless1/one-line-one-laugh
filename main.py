#!/usr/bin/env python3
"""One Line, One Laugh — make.fun entry.

Writes a single funny line (<= 140 chars) to /output/entry.txt.
"""

import os

LINE = (
    "I asked my smart speaker for a joke. It said, "
    "'I'm still learning' — the most honest thing anyone's "
    "said to me all year."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text == text.strip() and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
