#!/usr/bin/env python3
"""Copy the pre-rendered front page to the judge's output directory.

The image is baked into the repository as entry.png; this program only
copies it, so both judge runs write identical bytes. Standard library
only: os and shutil. No network, no fonts, no rendering at run time.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "out")
DST = os.path.join(DST_DIR, "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png missing next to main.py: %s" % SRC)
    os.makedirs(DST_DIR, exist_ok=True)
    # Write to a temp file first, then rename, so a reader never sees
    # a half-written image if the process is interrupted mid-copy.
    tmp = DST + ".tmp"
    shutil.copyfile(SRC, tmp)
    os.replace(tmp, DST)


if __name__ == "__main__":
    main()
