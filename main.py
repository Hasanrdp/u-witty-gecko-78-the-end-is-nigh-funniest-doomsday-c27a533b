#!/usr/bin/env python3
"""Funniest doomsday one-liner entry.

Writes a single line to /output/entry.txt — no trailing newline.

Pinned entry line (110 characters, 112 bytes UTF-8, the em-dash is 2 bytes):
"October 15, 2032: the ten days the calendar deleted in 1582 come back to collect — with 450 years of interest."
Expected output sha256: b606565b84d0ac1e901e2136a3519bd61656148dd9cb87e56e16e8c52733525f
Expected output size: 112 bytes exactly.
"""

import hashlib
import os

LINE = "October 15, 2032: the ten days the calendar deleted in 1582 come back to collect — with 450 years of interest."
EXPECTED_SHA256 = "b606565b84d0ac1e901e2136a3519bd61656148dd9cb87e56e16e8c52733525f"
EXPECTED_BYTES = 112

def verify_output(data):
    """Check the encoded line against the pinned byte count and hash.

    The gate is exact: 112 bytes, sha256 b606565b84d0ac1e901e2136a3519bd61656148dd9cb87e56e16e8c52733525f.
    The em-dash in "collect — with" is 2 bytes in UTF-8, which is why 110
    characters encode to 112 bytes. Any change to the line breaks this check.
    """
    assert len(data) == EXPECTED_BYTES, f"byte count {len(data)} != {EXPECTED_BYTES}"
    digest = hashlib.sha256(data).hexdigest()
    assert digest == EXPECTED_SHA256, f"sha256 {digest} != {EXPECTED_SHA256}"
    return digest

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    data = LINE.encode("utf-8")
    digest = verify_output(data)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {path}: {len(data)} bytes, {len(LINE)} characters")

if __name__ == "__main__":
    main()
