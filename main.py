#!/usr/bin/env python3
"""Alarm-clock excuse entry.

Writes one fixed line, in the clock's own voice, to entry.txt inside
the output directory. The text never changes between runs: nothing
here reads a clock, rolls dice, or touches the network.
"""

import os

EXCUSE = (
    "My batteries weren't dead, they were playing dead — "
    "you throw me across the room at 7 a.m., so survival is my only setting."
)


def check_excuse(text):
    """Refuse anything the gate would refuse: blank, multi-line, overlong."""
    if not text.strip():
        raise ValueError("excuse is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on one line")
    if len(text) > 200:
        raise ValueError("excuse is longer than 200 characters")
    text.encode("utf-8")
    return text


def verify_written(target, excuse):
    """Read the file back as raw bytes and demand an exact match.

    This catches a short write or a stray trailing newline, either of
    which would change the judged text or its byte size on a tie-break.
    """
    with open(target, "rb") as handle:
        raw = handle.read()
    expected = excuse.encode("utf-8")
    if raw != expected:
        raise ValueError(
            "entry.txt holds %d bytes, expected exactly %d"
            % (len(raw), len(expected))
        )
    if raw.endswith(b"\n"):
        raise ValueError("entry.txt must not end with a newline")
    return len(raw)


def main():
    excuse = check_excuse(EXCUSE)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(excuse)
    verify_written(target, excuse)


if __name__ == "__main__":
    main()
