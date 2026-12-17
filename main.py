#!/usr/bin/env python3
"""Emit the pillow alibi entry, after checking it fits the brief.

The entry is deliberately fixed text rather than generated at runtime:
the competition asks for one exact line, so this module's job is to
prove that line satisfies every constraint, then place it where the
judge expects to find it.
"""

import os
import tempfile
from pathlib import Path

# The single sentence spoken by the pillow, in its own defence.
ENTRY = "Your Honor, he flipped me to the cool side at 7:00, whispered 'five more minutes,' and somehow I'm the accomplice."

# Hard ceiling from the brief; the sentence above sits just under it.
CHARACTER_LIMIT = 158
FALLBACK_DESTINATION = "/output/entry.txt"


def check_entry(text: str) -> bytes:
    """Validate *text* and return its UTF-8 encoding.

    Raises ValueError with a specific reason when any rule is broken,
    so a future edit to ENTRY fails loudly instead of submitting junk.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if any(mark in text for mark in ("\n", "\r")):
        raise ValueError("entry must occupy exactly one line")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in text):
        raise ValueError("entry contains control characters")
    if len(text) > CHARACTER_LIMIT:
        raise ValueError(
            f"entry runs to {len(text)} characters, over the {CHARACTER_LIMIT} limit"
        )
    try:
        return text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry is not representable in UTF-8") from exc


def destination() -> Path:
    """Where the entry belongs: $OUTPUT_PATH when set, else the default."""
    chosen = os.environ.get("OUTPUT_PATH", "").strip()
    return Path(chosen) if chosen else Path(FALLBACK_DESTINATION)


def main() -> None:
    payload = check_entry(ENTRY)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write via a sibling temp file and rename, so a judge reading the
    # destination mid-run never sees a truncated entry.
    handle, staging = tempfile.mkstemp(dir=target.parent, prefix=".entry-")
    try:
        with os.fdopen(handle, "wb") as stream:
            stream.write(payload + b"\n")
        # mkstemp creates 0600 files; the entry is public, keep it readable.
        os.chmod(staging, 0o644)
        os.replace(staging, target)
    except BaseException:
        Path(staging).unlink(missing_ok=True)
        raise


if __name__ == "__main__":
    main()
