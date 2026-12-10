#!/usr/bin/env python3
"""Entry for make.fun: The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message to /output/entry.txt.
Stdlib only, no network.
"""

import os

LINE = (
    "Replaced the auth system with one function called trustMe() at 3am "
    "and moved the passwords into a folder named definitely_not_passwords, "
    "you're welcome."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
# not only white space. Refuse to write a line that would fail it, so a
# bad edit is caught here instead of on the server.
MAX_CHARS = 160


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > MAX_CHARS or "\n" in text:
        raise ValueError(
            f"entry line invalid: {len(text)} chars, must be 1-{MAX_CHARS} "
            "with no newline"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
