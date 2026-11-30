#!/usr/bin/env python3
"""Entry program for the make.fun news-image bounty.

Copies entry.png from the repository root to the output directory:
$MAKEFUN_OUTPUT_DIR if set, otherwise /output/entry.png.
Prints gate-limit warnings to stderr if the PNG is over 1 MiB,
larger than 1024x1024, or not a PNG at all (dimensions read from IHDR).
Standard library only.
"""
import hashlib
import os
import shutil
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def png_dimensions(path):
    """Return (width, height) from the PNG IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC or head[12:16] != b"IHDR":
        return None
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(src):
        print(f"error: {src} not found", file=sys.stderr)
        return 1
    try:
        dims = png_dimensions(src)
    except OSError as e:
        print(f"error: cannot read {src}: {e}", file=sys.stderr)
        return 1
    if dims is None:
        print("error: entry.png is not a valid PNG", file=sys.stderr)
        return 1
    width, height = dims
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"warning: entry.png is {size} bytes, over the 1 MiB limit",
              file=sys.stderr)
    if width > MAX_DIM or height > MAX_DIM:
        print(f"warning: entry.png is {width}x{height}, over the 1024x1024 limit",
              file=sys.stderr)

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    if sha256_file(src) != sha256_file(dst):
        print("error: copied file does not match entry.png", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({size} bytes, {width}x{height}, "
          f"sha256 {sha256_file(dst)[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
