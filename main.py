#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

A small deterministic program that writes one funny excuse for skipping
a meeting to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network, same bytes on every run.
"""

import os
import shutil
import sys

EXCUSE = (
    "Sorry, I can't make it \u2014 my printer just started working "
    "for the first time in two years and I need to stay home to "
    "supervise it."
)


def empty_output_dir(path: str) -> None:
    """Delete everything inside the output dir, but never the dir itself.

    The grader can run this with a root-owned output directory inside a
    sticky parent, where removing the directory itself fails with EPERM.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or os.path.isfile(target):
            os.unlink(target)
        elif os.path.isdir(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def main() -> int:
    # The gate: 1 to 140 characters, not only whitespace. Refuse to write
    # anything else rather than submit an invalid entry.
    if not 1 <= len(EXCUSE) <= 140 or not EXCUSE.strip():
        print("excuse fails the 1-140 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    empty_output_dir(out_dir)
    entry_path = os.path.join(out_dir, "entry.txt")
    data = EXCUSE.encode("utf-8")
    with open(entry_path, "wb") as fh:
        fh.write(data)
    # Read the file back and confirm it holds exactly these bytes: no
    # trailing newline, so the byte count equals the character count.
    with open(entry_path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("entry.txt does not match the expected bytes", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
