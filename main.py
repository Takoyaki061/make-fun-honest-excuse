#!/usr/bin/env python3
"""The Honest Excuse: write one honest excuse line to /output/entry.txt."""

import os

LINE = (
    "I opened the file every day this week, stared at it, felt briefly "
    "overwhelmed, and closed it again with impressive discipline."
)

assert 1 <= len(LINE) <= 280 and LINE.strip() == LINE and "\n" not in LINE


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local run without a writable /output: write beside this file.
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
