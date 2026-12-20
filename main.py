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


MAX_LINE_LENGTH = 200


def validate_line(line: str) -> None:
    """Guard the bounty rules before anything is written.

    The entry must be a single non-empty line of at most 200
    characters, with no newline characters anywhere in it.
    """
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters, "
            f"over the {MAX_LINE_LENGTH}-character limit"
        )


def main() -> None:
    validate_line(LINE)
    os.makedirs(OUTPUT_DIR, mode=0o755, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
