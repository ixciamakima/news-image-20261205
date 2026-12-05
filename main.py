#!/usr/bin/env python3
"""news-image-20261205: copy the pre-drawn front page to the output dir.

Standard library only: the grader runs this with nothing installed.
The image itself (entry.png, 1024x1024) is drawn locally and committed
beside this program; this program only copies it to the output dir,
so both runs write byte-identical output. No network, no clock, no
third-party imports: os and shutil are all it needs.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(DST_DIR, "entry.png")


def main():
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote", DST, os.path.getsize(DST), "bytes")


if __name__ == "__main__":
    main()
