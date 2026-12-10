#!/usr/bin/env python3
"""Write the first-day advice line to entry.txt."""

import os
import tempfile
from pathlib import Path

TEXT = (
    "Keep receipts: what you changed, why, and how to undo it; "
    "future you is a stranger with your permissions."
)
LIMIT = 140


def checked_bytes(value):
    if not 1 <= len(value) <= LIMIT:
        raise ValueError("text length is outside the allowed range")
    if value != value.strip():
        raise ValueError("text must not start or end with whitespace")
    if "\n" in value or "\r" in value:
        raise ValueError("text must fit on one line")
    for char in value:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("text must not contain control characters")
    return (value + "\n").encode("utf-8")


def output_file():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(chosen) if chosen else Path("/output")
    return directory / "entry.txt"


def save(destination, data):
    destination.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(
        dir=destination.parent, prefix=".entry.", suffix=".part"
    )
    temporary = Path(temporary_name)
    try:
        with os.fdopen(handle, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temporary, 0o644)
        os.replace(temporary, destination)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def main():
    data = checked_bytes(TEXT)
    destination = output_file()
    save(destination, data)
    if destination.read_bytes() != data:
        raise OSError("entry.txt did not verify after writing")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
