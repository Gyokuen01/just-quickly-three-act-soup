#!/usr/bin/env python3
"""Write the one-line excuse for the missed 9 AM call.

The competition gate reads /output/entry.txt as UTF-8 text of
1 to 120 characters. This program writes exactly one line,
with no trailing newline, and nothing else.
"""

import os

LINE = (
    "Sorry — Mum called at 8:55 'just quickly,' which in our "
    "family means a three-act play with a subplot about soup."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
