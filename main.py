"""Planet Earth v2.0 Patch Notes — one-line changelog entry writer.

Writes a single dry changelog-style patch note for Planet Earth v2.0
to /output/entry.txt. Stdlib only, no network, no input files.
"""

import os
import sys

ENTRY = (
    "Fixed: rain no longer falls only when you leave the house "
    "without an umbrella; precipitation is now randomised as "
    "originally intended."
)

MAX_CHARS = 180


def validate(line: str) -> None:
    """Gate: one line, UTF-8, 1-180 chars, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, over the {MAX_CHARS} cap"
        )
    line.encode("utf-8")


def main() -> int:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
