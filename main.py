#!/usr/bin/env python3
"""news-image-20261206 entry program (Python 3.13, standard library only).

The finished front page lives in this repository as ``entry.png``; this
program copies it to the output directory byte for byte, after checking it
passes the competition's PNG gate (whole PNG, at most 1 MiB, at most
1024x1024 pixels). If any check fails it stops with a clear error instead
of writing anything.

No network, no randomness, no clock: two runs write identical bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def picture_size(path):
    """A PNG's (width, height) from its IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 29 or head[:8] != PNG_MAGIC:
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def picture_is_whole(path):
    """True when the file ends with a complete PNG IEND chunk."""
    with open(path, "rb") as fh:
        fh.seek(-12, os.SEEK_END)
        tail = fh.read(12)
    return len(tail) == 12 and tail[4:8] == b"IEND"


def picture_refusals(path):
    """Each gate limit the picture at ``path`` is past, one line each."""
    size = picture_size(path)
    nbytes = os.path.getsize(path)
    found = []
    if nbytes > MAX_BYTES:
        found.append(
            f"picture cap: entry.png is {nbytes:,} bytes "
            f"(max {MAX_BYTES:,})"
        )
    if size is None:
        found.append(
            "picture: entry.png is not a PNG (its first bytes are not "
            "the PNG magic)"
        )
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        found.append(
            f"picture cap: entry.png is {size[0]}x{size[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    elif size[0] < 1 or size[1] < 1:
        found.append(
            f"picture cap: entry.png is {size[0]}x{size[1]} pixels (min 1x1)"
        )
    if size is not None and not picture_is_whole(path):
        found.append(
            "picture: entry.png is truncated (no complete IEND chunk "
            "at the end of the file)"
        )
    return found


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dest = os.path.join(out_dir, "entry.png")

    refusals = picture_refusals(source)
    if refusals:
        print(f"main.py: {source} fails the picture gate "
              f"({len(refusals)} reason{'s' if len(refusals) != 1 else ''}):",
              file=sys.stderr)
        for line in refusals:
            print(f"  {line}", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, dest)
    size = picture_size(dest)
    print(f"main.py: copied entry.png "
          f"({os.path.getsize(dest):,} bytes, {size[0]}x{size[1]} pixels) "
          f"to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
