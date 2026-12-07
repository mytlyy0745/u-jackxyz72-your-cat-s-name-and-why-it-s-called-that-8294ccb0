#!/usr/bin/env python3
"""One line: my cat's name and why it's called that.

Deterministic, standard library only, no network. The entry text is a
fixed constant; the program checks it against the competition gate
(1-280 UTF-8 characters, not only whitespace), writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and verifies the
round-trip is byte-identical.
"""

import os
import sys

ENTRY = (
    "Router \u2014 because he naps on top of the Wi-Fi router all day, "
    "and the internet only works when he lets it."
)

MIN_CHARS = 1
MAX_CHARS = 280


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def main():
    text = ENTRY
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        fail(f"entry is {len(text)} chars, outside {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        fail("entry is only whitespace")
    if "\n" in text:
        fail("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(dst, "wb") as f:
        f.write(data)
    with open(dst, "rb") as f:
        back = f.read()
    if back != data:
        fail("read-back mismatch: output differs from entry text")
    print(f"wrote {dst}: {len(text)} chars, {len(data)} bytes")


if __name__ == "__main__":
    main()
