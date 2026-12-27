#!/usr/bin/env python3
"""The Penguin on the Night Shift at the Tiny Lighthouse.

One square picture, no caption: a lone penguin in a red scarf and
nightcap keeps the lamp of a tiny red-and-white lighthouse burning
through the night. One flipper polishes the great lens, the other
holds a steaming mug of cocoa, and his eyes are half closed with
the effort of staying awake. Below, three little sailboats with
sleepy closed-eye sails drift home through the warm beam, guided
like drowsy children. Funny and warm, and the whole story lands in
a single glance.

The picture was generated from a written concept (the smallest
keeper, the sleepiest boats, golden light against a blue night)
and is committed to this repository as entry.jpg. This program
copies it, byte for byte, to /output/entry.png, which is where the
competition harness looks. The bytes are a JPEG; the rules accept
a whole PNG or JPEG at that path, at most 1 MiB and exactly 1024
by 1024 pixels.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
TARGET = "/output/entry.png"
MAX_BYTES = 1_048_576  # 1 MiB, the scorer's ceiling


def jpeg_size(path: str) -> tuple[int, int]:
    """Read (width, height) from the JPEG start-of-frame marker.

    A lighthouse beam is only useful if it is aimed true, so the
    program verifies the picture really is 1024 by 1024 before
    copying it out. Standard library only: walk the marker
    segments until a start-of-frame segment (0xC0-0xCF, except
    the non-frame markers 0xC4, 0xC8 and 0xCC) turns up.
    """
    data = open(path, "rb").read()
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG file")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"lost marker sync at byte {pos}")
        marker = data[pos + 1]
        length = int.from_bytes(data[pos + 2 : pos + 4], "big")
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = int.from_bytes(data[pos + 5 : pos + 7], "big")
            width = int.from_bytes(data[pos + 7 : pos + 9], "big")
            return width, height
        pos += 2 + length
    raise ValueError("no start-of-frame marker found")


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing picture: {SOURCE}", file=sys.stderr)
        return 1
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"picture too large: {size} bytes", file=sys.stderr)
        return 1
    width, height = jpeg_size(SOURCE)
    if (width, height) != (1024, 1024):
        print(f"picture is {width}x{height}, need 1024x1024", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    digest = hashlib.sha256(open(TARGET, "rb").read()).hexdigest()
    print(f"wrote {TARGET}: {size} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
