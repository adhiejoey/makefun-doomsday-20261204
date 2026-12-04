#!/usr/bin/env python3
"""Doomsday prediction entry shipper for make.fun.

entry.txt (beside this script) holds the prediction. The script
checks the house gate — valid UTF-8, a single line, between 1 and
200 characters, not just whitespace — and then copies the file
byte-for-byte into $MAKEFUN_OUTPUT_DIR (or /output when the variable
is unset). Success exits 0; a failed check prints to stderr and
exits 1.
"""

import os
import sys

CHAR_MAX = 200


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(root, "entry.txt")
    if not os.path.exists(source):
        print("error: entry.txt not found beside main.py", file=sys.stderr)
        return 1
    with open(source, "rb") as handle:
        raw = handle.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("error: entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    if text.strip() == "":
        print("error: entry is blank", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > CHAR_MAX:
        print(
            "error: entry is %d characters, over the %d limit"
            % (len(text), CHAR_MAX),
            file=sys.stderr,
        )
        return 1
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(destination, exist_ok=True)
        with open(os.path.join(destination, "entry.txt"), "wb") as handle:
            handle.write(raw)
    except OSError as exc:
        print("error: cannot write output entry.txt: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
