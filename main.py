#!/usr/bin/env python3
"""Indonesia in One Line — entry 1.

Writes one promotional line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output).

The line sells Indonesia as a single day: rendang slow-cooked for
eight hours for breakfast, a waterfall to swim under for lunch, and
a sunset over Uluwatu for dinner — then dares the reader to book
before their friends do. One concrete thing per meal, each something
a reader can taste, stand under, or watch; the twist lands in the
last clause, where the sunset makes the reader's own photos look
like lies.
"""

import os
import sys

LINE = (
    "In Indonesia, breakfast is rendang slow-cooked for eight hours, "
    "lunch is a waterfall you swim under, and dinner is a sunset over "
    "Uluwatu that makes your phone photos look like lies \u2014 book "
    "the flight before your friends do."
)

MAX_CHARS = 280


def main() -> int:
    text = LINE.strip()
    if not text:
        print("entry line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry line is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        print(f"read-back mismatch: entry.txt holds {len(written)} chars, "
              f"expected {len(text)}", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
