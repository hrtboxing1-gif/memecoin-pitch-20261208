#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry for make.fun.

The pitch is a made-up memecoin name plus one funny sentence, kept in
entry.txt next to this file. This program's only job is to hand that exact
text to the judge through the output file and print it.

Standard library only. No network access, no command-line arguments.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_entry():
    """Read the entry recorded in this repository."""
    recorded = HERE / "entry.txt"
    return recorded.read_text(encoding="utf-8")


CHAR_LIMIT = 160


def problems(text):
    """Return every way the entry breaks the gate, or an empty list.

    Second-pass validation, run before anything is emitted: the sealed
    gate only accepts UTF-8 text of 1 to 160 characters, not only white
    space, and the brief wants one invented coin name plus one pitch
    sentence.
    """
    found = []
    if text.strip() == "":
        found.append("entry is blank")
    if text != text.strip():
        found.append("entry starts or ends with blank space")
    if "\n" in text or "\r" in text:
        found.append("entry must be a single line")
    if "\t" in text:
        found.append("entry must not contain tab characters")
    if len(text) < 1 or len(text) > CHAR_LIMIT:
        found.append(
            "entry is %d characters, outside the 1-%d range"
            % (len(text), CHAR_LIMIT)
        )
    byte_len = len(text.encode("utf-8"))
    if byte_len > 320:
        found.append("entry is %d bytes, over the 320-byte safety cap" % byte_len)
    if "DustBunny Coin" not in text or "($DUST)" not in text:
        found.append("entry must name the coin and its ticker")
    words = text.split()
    if len(words) < 8:
        found.append("entry is only %d words, too short to be a pitch" % len(words))
    if "backed 1:1" not in text:
        found.append("entry must carry its straight-faced backing claim")
    if text and text[-1] not in ".!?":
        found.append("entry must end with proper punctuation")
    return found


def publish(text):
    """Write the entry where the judge reads it, then print it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        print("output file did not round-trip cleanly", file=sys.stderr)
        sys.exit(1)
    print(text)


def main():
    entry = load_entry()
    bad = problems(entry)
    if bad:
        for item in bad:
            print("refusing to emit entry: " + item, file=sys.stderr)
        sys.exit(1)
    publish(entry)


if __name__ == "__main__":
    main()
