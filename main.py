"""One-Line Memecoin Pitch: SnoozeCoin.

Invented memecoin, pitched with a completely straight face in one
sentence: SnoozeCoin lets you snooze your losses the way an alarm
clock lets you snooze waking up — nine more minutes, forever. The
name and the pitch need each other: the snooze button is the whole
product, and the promise is delivered like a real feature.

This program writes exactly that one sentence to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Pure standard library, deterministic, no network, no input, no
trailing newline. It refuses to write anything but a valid entry:
it checks the length itself (the gate wants 1-160 characters) and
re-reads the file to prove the bytes match what it meant to write.
"""

import os

PITCH = (
    "SnoozeCoin: the coin that lets you snooze your losses "
    "for nine more minutes, forever."
)


def main() -> None:
    if not 1 <= len(PITCH) <= 160:
        raise SystemExit(
            "pitch must be 1-160 characters, got %d" % len(PITCH)
        )
    if PITCH != PITCH.strip() or "\n" in PITCH:
        raise SystemExit(
            "pitch must be a single line with no surrounding whitespace"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    data = PITCH.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("verification failed: entry.txt does not match")


if __name__ == "__main__":
    main()
