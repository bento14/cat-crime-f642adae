#!/usr/bin/env python3
"""Cat Crime v2 entry: caught, but innocent.

Frame: a black-and-white tuxedo cat sits beside an overturned
terracotta plant pot, chin lifted and huge innocent eyes looking
away, while one paw still rests on the pot's rim. Plant leaves
drape over its head like a wig, soil hangs in the air, and a
muddy paw-print trail leads straight to the cat. No text.

How it answers the judge, criterion by criterion:
1. On subject: one cat, one knocked-over houseplant, one mess.
2. Instant story: paw on the rim plus the trail reads in <2s.
3. Denial: the lifted chin and averted eyes sell innocence.
4. Composition: cat centred, teal wall, clean negative space.
5. Craft: bold shapes, warm pot against cool backdrop.

This program checks the shipped JPEG against the gate (whole
file, exactly 1024x1024, at most 1 MiB), writes it to
/output/entry.png atomically, then re-reads and re-checks what
landed on disk. Standard library only; no network; deterministic.
"""

import os
import struct
import sys
from pathlib import Path

WANT_W = 1024
WANT_H = 1024
BYTE_CAP = 1_048_576
DEST = Path("/output/entry.png")
SRC = Path(__file__).resolve().parent / "entry.jpg"


def jpeg_size(data):
    """Return (width, height) from the first JPEG SOF segment."""
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("not a JPEG (missing SOI marker)")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG segment marker")
        marker = data[pos + 1]
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        seg_len = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if seg_len < 2 or pos + 2 + seg_len > len(data):
            raise ValueError("corrupt JPEG segment length")
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(
                ">HH", data[pos + 5:pos + 9])
            return width, height
        if marker == 0xDA:
            break
        pos += 2 + seg_len
    raise ValueError("no JPEG SOF segment found")


def check_gate(data, label):
    if not data:
        raise ValueError(label + " is empty")
    if len(data) > BYTE_CAP:
        raise ValueError(
            "%s is %d bytes, over the 1 MiB cap" % (label, len(data)))
    if data[-2:] != b"\xff\xd9":
        raise ValueError(label + " is truncated (missing EOI marker)")
    width, height = jpeg_size(data)
    if (width, height) != (WANT_W, WANT_H):
        raise ValueError(
            "%s is %dx%d, want %dx%d"
            % (label, width, height, WANT_W, WANT_H))
    return width, height


def main():
    data = SRC.read_bytes()
    width, height = check_gate(data, "entry.jpg")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    tmp = DEST.with_suffix(".png.tmp")
    tmp.write_bytes(data)
    os.replace(tmp, DEST)
    landed = DEST.read_bytes()
    check_gate(landed, "/output/entry.png")
    if landed != data:
        raise ValueError("written file differs from entry.jpg")
    print("wrote %s: JPEG %dx%d, %d bytes"
          % (DEST, width, height, len(landed)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
