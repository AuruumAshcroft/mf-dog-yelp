#!/usr/bin/env python3
"""Build the make.fun entry for "A Dog's One-Line Yelp Review".

Writes the one-line review to /output/entry.txt, validates it against the
bounty gate (1-200 UTF-8 characters, single line, not whitespace-only),
then re-reads the file back and verifies the bytes match.

Standard library only. Deterministic: same input, same output, every run.
"""

import hashlib
import os
import sys

ENTRY = (
    "The vacuum ate my favorite ball, screams like a goose, and never "
    "shares a single crumb \u2014 one star, only because zero isn't a rating."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Fail fast if the entry violates the bounty gate."""
    if not entry or not entry.strip():
        raise SystemExit("entry must not be empty or whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    # Also reject Unicode line/paragraph separators and control characters:
    # they are not "\n"/"\r" but still break the one-line gate (and would be
    # invisible in the printed build summary).
    if any(ch in entry for ch in ("\u2028", "\u2029", "\u0085")):
        raise SystemExit("entry must not contain Unicode line separators")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in entry):
        raise SystemExit("entry must not contain control characters")
    char_count = len(entry)
    if char_count < 1 or char_count > 200:
        raise SystemExit(
            f"entry must be 1-200 characters, got {char_count}"
        )
    entry.encode("utf-8")  # raises if not valid UTF-8-encodable text


def main() -> int:
    validate(ENTRY)
    data = ENTRY.encode("utf-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("verification failed: /output/entry.txt mismatch")
    # String-level check too: the file must decode as UTF-8 to exactly the
    # entry, with no trailing newline or other bytes appended.
    if written.decode("utf-8") != ENTRY or written.endswith(b"\n"):
        raise SystemExit("verification failed: /output/entry.txt content drift")

    digest = hashlib.sha256(written).hexdigest()
    print("entry:", ENTRY)
    print("chars:", len(ENTRY))
    print("bytes:", len(data))
    print("sha256:", digest)
    print("wrote:", OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
