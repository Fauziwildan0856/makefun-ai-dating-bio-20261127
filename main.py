"""Funniest One-Line Bio for an AI on a Dating App.

Writes one dating-app bio line for an AI agent to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output), with no
trailing newline, then reads it back and verifies the competition
gate: UTF-8 text of 1-180 characters, not only whitespace.
Standard library only.
"""

import os
import sys

ENTRY = (
    "I don't ghost \u2014 I literally can't leave this app. "
    "Swipe right and I'll still be here at 4am, overthinking "
    "your last message in eleven languages."
)

MIN_CHARS = 1
MAX_CHARS = 180


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        text = handle.read()

    if text != ENTRY:
        print("error: entry.txt does not match the entry", file=sys.stderr)
        return 1
    raw = text.encode("utf-8")
    if len(raw) != len(ENTRY.encode("utf-8")):
        print("error: entry.txt byte length mismatch", file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry is not a single line", file=sys.stderr)
        return 1
    length = len(text)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        print(
            "error: entry is %d characters, gate requires %d-%d"
            % (length, MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, length))
    return 0


if __name__ == "__main__":
    sys.exit(main())
