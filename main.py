#!/usr/bin/env python3
"""Write the one-line gold-vs-Bitcoin answer to /output/entry.txt.

Competition: Gold or Bitcoin: One Line, One Year Out.
The gate requires /output/entry.txt to be UTF-8 text of 1 to 140
characters, not only whitespace, on a single line. The line names a pick
and gives a concrete, economically literate reason, and faces the main
risk in its own pick instead of dodging it.
"""

import os
import sys

ENTRY = (
    "Bitcoin: issuance trails gold's mine growth under a hard 21M cap, "
    "so as real yields fall scarcity wins \u2014 but a crash could halve "
    "it first."
)

MAX_CHARS = 140


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read the artifact back and re-check it exactly as the gate does:
    # the file on disk, not the string in memory, is what gets judged.
    with open(path, "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    if written != text:
        print("entry.txt on disk differs from the entry text", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            "entry.txt on disk is %d chars, outside 1-%d"
            % (len(written), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not written.strip() or "\n" in written or "\r" in written:
        print("entry.txt on disk is not a single non-blank line", file=sys.stderr)
        return 1
    print("wrote %d chars to %s (verified on disk)" % (len(text), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
