# SPDX-License-Identifier: MIT
"""Copy the shipped entry.png (night-shift operator mission patch) to /output.

Stdlib only: the grader image has no Pillow, so the artwork rendered by
render_entry.py ships in the repo and this program just validates + copies it.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
MAX_BYTES = 1_048_576
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png too large: {size} > {MAX_BYTES}")
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != PNG_SIG or head[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a PNG with an IHDR header")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png must be 1024x1024, got {width}x{height}")
    return size, width, height


def main():
    size, width, height = check_png(SRC)
    os.makedirs(os.path.dirname(DST) or ".", exist_ok=True)
    shutil.copyfile(SRC, DST)
    out_size, _, _ = check_png(DST)
    if out_size != size:
        print(f"copy size mismatch: {out_size} != {size}", file=sys.stderr)
        raise SystemExit(1)
    print(f"wrote {DST}: {width}x{height}, {size} bytes")


if __name__ == "__main__":
    main()
