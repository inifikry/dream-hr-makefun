#!/usr/bin/env python3
"""Write the one-line oversleeping excuse to /output/entry.txt."""

import os

LINE = (
    "At 7 I dreamed my boss approved today off, so I slept in "
    "rather than make dream-HR redo the paperwork."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, not only white space.
    assert 1 <= len(LINE) <= 120
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
