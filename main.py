#!/usr/bin/env python3
"""Write the make.fun entry (a single username) to /output/entry.txt.

The entry is one word, no spaces, exactly 11 characters. The file is written
with no trailing newline so the bytes on disk are exactly the entry string.
"""

import argparse
import os
import sys

ENTRY = "quietwren98"
DEFAULT_OUT = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 30


def validate(entry):
    """Return the entry if it is a single non-blank token of 1-30 chars."""
    if not entry or not entry.strip():
        raise ValueError("entry is empty or whitespace-only")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if any(ch.isspace() for ch in entry):
        raise ValueError("entry must be a single word with no spaces")
    if not (MIN_LEN <= len(entry) <= MAX_LEN):
        raise ValueError(
            "entry length %d outside %d-%d" % (len(entry), MIN_LEN, MAX_LEN)
        )
    return entry


def write_entry(entry, out):
    parent = os.path.dirname(os.path.abspath(out))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as fh:
        fh.write(entry)
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the one-word make.fun entry to a file."
    )
    parser.add_argument(
        "--out",
        default=DEFAULT_OUT,
        help="output path (default: %s)" % DEFAULT_OUT,
    )
    args = parser.parse_args(argv)

    try:
        entry = validate(ENTRY)
    except ValueError as exc:
        sys.stderr.write("invalid entry: %s\n" % exc)
        return 2

    write_entry(entry, args.out)
    print(args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
