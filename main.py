"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

The picture: an editorial cartoon of a golden retriever sitting
proudly, upright as a king, in the middle of a sofa cushion that has
well and truly exploded. White stuffing fluff drifts over the torn
cushion, the sofa seat and the floor; one puff sits on the dog's head
and another on its nose, both pointedly ignored. Chin raised, eyes
half-lidded, smug as anything, the dog delivers the whole defence in
one speech bubble: "It was like that when I got here." The intact
cushion beside it is the only witness, and it is not talking.

This program validates the bundled picture against the contest caps
(PNG, at most 1024x1024 pixels, at most 1 MiB, whole file) and writes
it to /output/entry.png, or to $MAKEFUN_OUTPUT/entry.png when that
variable is set (local testing).
"""

import os
import shutil
import struct
import sys

MAX_PIXELS = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path):
    """Return (width, height) read from the PNG IHDR chunk."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        raise ValueError("denial.png is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("denial.png has no IHDR chunk")
    return struct.unpack(">II", header[16:24])


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "denial.png")

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        raise ValueError(f"denial.png is {size} bytes, over the 1 MiB cap")
    width, height = png_dimensions(src)
    if width > MAX_PIXELS or height > MAX_PIXELS:
        raise ValueError(f"denial.png is {width}x{height}, over 1024x1024")
    # The scorer wants a whole PNG: require the trailing IEND chunk so
    # a truncated file fails here, loudly, instead of at grading time.
    with open(src, "rb") as fh:
        fh.seek(-12, os.SEEK_END)
        if fh.read(12)[4:8] != b"IEND":
            raise ValueError("denial.png is truncated (no IEND chunk)")

    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dest)
    if os.path.getsize(dest) != size:
        raise ValueError("entry.png copy came out a different size")
    print(f"wrote {dest}: {width}x{height} PNG, {size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
