#!/usr/bin/env python3
"""Persist a single first-day advice line."""

from pathlib import Path
import os

ADVICE = "Keep receipts: what you changed, why, and how to undo it; future you is a stranger with your permissions."
MAX_CHARS = 199


def render_advice():
    if not ADVICE or len(ADVICE) > MAX_CHARS:
        raise ValueError("advice length is not allowed")
    if ADVICE.strip() != ADVICE:
        raise ValueError("advice has surrounding whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in ADVICE):
        raise ValueError("advice contains a control character")
    return ADVICE.encode("utf-8") + b"\n"


def target_path():
    folder = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder).expanduser() / "entry.txt"


def store(payload):
    destination = target_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    staging = destination.with_name(destination.name + ".staging")
    with staging.open("wb") as handle:
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(staging, 0o644)
    staging.replace(destination)
    if destination.read_bytes() != payload:
        raise OSError("stored advice failed verification")


def run():
    store(render_advice())
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
