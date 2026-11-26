#!/usr/bin/env python3
"""Copy the rendered front page to the grader output directory.

Standard library only: no third-party imports, so this runs in the
grader's bare environment. The image itself is rendered at build time
by gen.py at build time and committed as entry.png next to this file. The copy
is verified by byte size so a truncated write fails loudly instead of
submitting a broken image.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    dst = os.path.join(outdir, "entry.png")
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(SRC, dst)
    if os.path.getsize(SRC) != os.path.getsize(dst):
        raise SystemExit("copy incomplete: size mismatch")


if __name__ == "__main__":
    main()
