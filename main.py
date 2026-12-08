#!/usr/bin/env python3
"""SnoozeCoin: a one-line memecoin pitch for make.fun.

The pitch plays on the snooze button: every trader knows the urge to
put off facing a red portfolio for "just nine more minutes", so the coin
promises exactly that delay, forever. One sentence is the whole entry,
which is why the script writes it verbatim and verifies it byte for byte.

Writes exactly one sentence to entry.txt in the output directory, with
no trailing newline, then reads the file back and verifies the written
bytes match the intended sentence before exiting 0.
"""

import os
import sys

ENTRY = "SnoozeCoin: the coin that lets you snooze your losses for nine more minutes, forever."


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: entry.txt bytes do not match the intended sentence", file=sys.stderr)
        return 1
    print("wrote %d bytes to %s" % (len(data), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
