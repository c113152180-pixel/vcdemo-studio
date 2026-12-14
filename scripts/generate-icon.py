#!/usr/bin/env python3
"""Generate app-icon.png (1024x1024) using only the Python standard library.

The repository intentionally stores no binary icon files: run this script,
then `npm run tauri icon app-icon.png` to create every platform icon
(.ico / .icns / PNG sizes) under src-tauri/icons/.
"""

import struct
import zlib

SIZE = 1024
CIRCLES = [
    (512, 360, (255, 59, 48)),
    (380, 540, (52, 199, 89)),
    (644, 540, (10, 132, 255)),
]
RADIUS = 190


def pixel(x, y):
    # Vertical navy gradient background with rounded corners.
    t = y / SIZE
    r, g, b = int(13 + 10 * t), int(27 + 30 * t), int(62 + 70 * t)
    a = 255
    corner = 200
    for cx, cy in ((corner, corner), (SIZE - corner, corner),
                   (corner, SIZE - corner), (SIZE - corner, SIZE - corner)):
        in_x = x < corner if cx == corner else x > SIZE - corner
        in_y = y < corner if cy == corner else y > SIZE - corner
        if in_x and in_y and (x - cx) ** 2 + (y - cy) ** 2 > corner ** 2:
            a = 0
    # Overlapping translucent RGB circles.
    for cx, cy, (cr, cg, cb) in CIRCLES:
        if (x - cx) ** 2 + (y - cy) ** 2 <= RADIUS ** 2:
            alpha = 0.75
            r = int(cr * alpha + r * (1 - alpha))
            g = int(cg * alpha + g * (1 - alpha))
            b = int(cb * alpha + b * (1 - alpha))
    return bytes((r, g, b, a))


def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


def main():
    raw = b"".join(
        b"\x00" + b"".join(pixel(x, y) for x in range(SIZE))
        for y in range(SIZE)
    )
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", SIZE, SIZE, 8, 6, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    with open("app-icon.png", "wb") as fh:
        fh.write(png)
    print("app-icon.png written (%d bytes)" % len(png))


if __name__ == "__main__":
    main()
