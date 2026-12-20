#!/usr/bin/env python3
"""The Mistake of Staying — a one-line out-of-office auto-reply.

Writes the single entry line to /output/entry.txt.
"""

import os

LINE = (
    "I am out of office. If this is urgent, please contact "
    "someone who made the mistake of staying."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, mode=0o755, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
