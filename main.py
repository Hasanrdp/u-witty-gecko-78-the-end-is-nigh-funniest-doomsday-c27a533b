#!/usr/bin/env python3
"""The End Is Nigh - u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b.

Writes one doomsday prediction, a single line naming the day the world ends
and a short funny reason for it, to entry.txt in the output directory the
harness provides (MAKEFUN_OUTPUT_DIR, else /output).

The line is deterministic: the program writes the same 112 bytes on every
run, and it checks those bytes against a pinned SHA-256 and byte count
before it reports success, so a changed output can never slip through
silently. Pure Python standard library, no network, no randomness, no
input read, no files read.
"""

import hashlib
import os
import sys

LINE = "October 15, 2032: the ten days the calendar deleted in 1582 come back to collect \u2014 with 450 years of interest."
EXPECTED_SHA256 = "b606565b84d0ac1e901e2136a3519bd61656148dd9cb87e56e16e8c52733525f"
EXPECTED_BYTES = 112
EXPECTED_CHARS = 110
GATE_MAX_CHARS = 200


def output_dir():
    """Where the harness wants the entry: its env var, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check_line(line):
    """The gate, applied locally: 1 to 200 UTF-8 characters, not blank."""
    if not (1 <= len(line) <= GATE_MAX_CHARS):
        return f"line is {len(line)} characters, gate needs 1 to {GATE_MAX_CHARS}"
    if not line.strip():
        return "line is only white space"
    data = line.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        return f"line is {len(data)} bytes, expected {EXPECTED_BYTES}"
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        return "line does not match the pinned SHA-256"
    return None


def main():
    problem = check_line(LINE)
    if problem:
        print(f"entry invalid: {problem}", file=sys.stderr)
        return 1

    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)

    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("entry invalid: file on disk differs from the line", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("entry invalid: file on disk fails the pinned SHA-256", file=sys.stderr)
        return 1

    print(f"wrote {path}: {len(written)} bytes, {len(LINE)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
