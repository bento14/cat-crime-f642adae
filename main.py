#!/usr/bin/env python3
"""Cat Crime Scene: Wordless Comedy.

Writes one wordless comic illustration (proud orange tabby beside an
overturned flowerpot, leaf on head, muddy paw, paw-print trail) to
/output/entry.png. The image is the 1024x1024 JPEG shipped beside
this file as entry.jpg; the gate accepts a whole PNG or JPEG up to
1 MiB at 1024x1024, and this program validates size, wholeness and
dimensions before writing. Standard library only, no network, and
no text anywhere in the image.
"""
import os
import struct
import sys

MAX_BYTES = 1024 * 1024
WANT_W = 1024
WANT_H = 1024


def jpeg_size(data):
    """Return (width, height) parsed from a JPEG's SOF marker."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        raise ValueError("not a JPEG (missing SOI marker)")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            raise ValueError("corrupt JPEG marker stream")
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = struct.unpack(">H", data[i + 5:i + 7])[0]
            width = struct.unpack(">H", data[i + 7:i + 9])[0]
            return width, height
        seg_len = struct.unpack(">H", data[i + 2:i + 4])[0]
        i += 2 + seg_len
    raise ValueError("no SOF marker found in JPEG")


def load_entry():
    """Read entry.jpg from beside this file (or the working dir)."""
    here = os.path.dirname(os.path.abspath(__file__))
    for candidate in (os.path.join(here, "entry.jpg"), "entry.jpg"):
        if os.path.exists(candidate):
            with open(candidate, "rb") as f:
                return f.read()
    raise FileNotFoundError("entry.jpg not found beside main.py")


def main():
    data = load_entry()
    assert 0 < len(data) <= MAX_BYTES, "entry size out of gate range"
    assert data[-2:] == b"\xff\xd9", "JPEG is truncated (no EOI)"
    width, height = jpeg_size(data)
    assert (width, height) == (WANT_W, WANT_H), "entry must be 1024x1024"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(data)
    # Finisher review: re-read and confirm the entry landed intact.
    with open("/output/entry.png", "rb") as f:
        assert f.read() == data
    print(f"wrote /output/entry.png {len(data)} bytes {width}x{height}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
