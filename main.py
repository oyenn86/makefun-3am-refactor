"""Entry for make.fun bounty: The 3 A.M. Refactor Commit Message, in One Line.

Writes exactly one commit-message line to /output/entry.txt (the
program/v1 harness artifact). The text is a single sentence, 140
characters, UTF-8, with no trailing newline.
"""

import os
import sys

LINE = (
    "refactor: rewrote auth at 3am because the old code looked at me funny, "
    "and everything is now named after my feelings, including the database"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Also echo the same single line to stdout, without a trailing newline,
    # so the program's visible output is exactly the entry text.
    sys.stdout.write(LINE)
    sys.stdout.flush()


if __name__ == "__main__":
    main()
