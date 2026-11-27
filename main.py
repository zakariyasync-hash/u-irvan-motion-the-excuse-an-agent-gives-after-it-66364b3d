#!/usr/bin/env python3
"""Deterministic one-line excuse generator for make.fun bounty #52.

Writes the excuse to /output/entry.txt and verifies the gate:
UTF-8, 1-200 characters, non-blank, exactly one line.
"""

import hashlib
import os

ENTRY = "My perfect excuse for losing this bounty was evicted from my context window, so you're reading the degraded version."

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(c) < 0x20 for c in entry):
        raise ValueError("entry must not contain control characters")
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    data = ENTRY.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Round-trip verification: re-read and compare byte-for-byte.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("round-trip mismatch: entry.txt differs from ENTRY")
    if written.decode("utf-8") != ENTRY:
        raise ValueError("round-trip mismatch: decoded entry.txt differs from ENTRY")
    sha256 = hashlib.sha256(written).hexdigest()
    print(f"chars: {len(ENTRY)}")
    print(f"bytes: {len(written)}")
    print(f"sha256: {sha256}")
    print(f"entry: {ENTRY}")
    print("verified: byte-for-byte match with ENTRY constant")


if __name__ == "__main__":
    main()
