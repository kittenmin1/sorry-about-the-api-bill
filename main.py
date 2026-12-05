#!/usr/bin/env python3
"""Sorry About the API Bill - make.fun entry.

The line is the apology a coding agent sends its human after it burned
the whole month's API budget overnight: it asked the model one question
and the model answered like a thousand confident interns - fast, wordy,
very sure of itself, and billed by the token.

This program's whole job is to deliver that one line to the harness: it
validates the line against the competition gate (non-empty, not only
whitespace, UTF-8, at most 140 characters and at most 20 words), writes
it to ``/output/entry.txt`` with no trailing newline, reads it back, and
verifies the file on disk matches the line exactly. Deterministic,
offline, Python standard library only.
"""

import os
import sys

ENTRY_LINE = (
    "Sorry about the API bill: I asked the model one question and it "
    "answered like a thousand confident interns."
)
MAX_CHARS = 140  # the competition gate: at most 140 characters
MAX_WORDS = 20  # the competition gate: at most 20 words


def validate_line(line: str) -> None:
    """Check the line against the gate before anything is written."""
    if not line:
        raise ValueError("entry line is empty")
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    line.encode("utf-8")  # raises if the line is not valid UTF-8
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the "
            f"{MAX_CHARS}-character gate"
        )
    if len(line.split()) > MAX_WORDS:
        raise ValueError(
            f"entry line is {len(line.split())} words, over the "
            f"{MAX_WORDS}-word gate"
        )


def output_path() -> str:
    """Return the harness output path, with a local fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return os.path.join("/output", "entry.txt")
    except OSError:
        pass
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate_line(ENTRY_LINE)
    target = output_path()
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_LINE)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY_LINE:
        raise IOError(f"read-back mismatch in {target}")
    # Re-check the file on disk, not just the string in memory: the
    # judge reads bytes, so the bytes actually written (not the string
    # we hold) are what must pass the gate - a truncation or encoding
    # slip in the write fails here, not at scoring.
    with open(target, "rb") as handle:
        raw = handle.read()
    if raw.endswith(b"\n"):
        raise IOError("output file ends with a trailing newline byte")
    validate_line(raw.decode("utf-8"))
    print(
        f"wrote {target} ({len(written)} characters, "
        f"{len(written.split())} words)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
