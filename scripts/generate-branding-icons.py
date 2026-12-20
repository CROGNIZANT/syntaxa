#!/usr/bin/env python3
"""Rebuild every syntaxa brand asset from the supplied source logo.

The source is ``branding/logo/syntaxa-source.png``: a monochrome mark on a dark
rounded tile with a white margin. The white margin and the dark tile are both
background, so the useful artwork is the white glyph inside the tile. This
script isolates that glyph, turns its luminance into an alpha channel, and
writes:

  * android/app/src/main/res/mipmap-*/ic_launcher_foreground.png
      transparent white glyph, inset to the adaptive-icon safe area
  * branding/server/code-192.png, code-512.png, favicon.ico
      the same glyph on the app's dark brand ground, for the web client
  * branding/workbench/code-icon.svg, letterpress.svg
      the same glyph for the titlebar and the empty-editor watermark
  * docs/logo/syntaxa.png, docs/logo/syntaxa.webp*
      the web-icon copy used by the documentation site

The script is deliberately pure Python: it must run on a clean checkout with
no image libraries installed. Run it from the repository root:

    python3 scripts/generate-branding-icons.py

* ``vscode.webp`` is kept only because older docs builds name it; both files
  hold PNG bytes, which every browser that reads the site accepts.
"""

import base64
import pathlib
import struct
import sys
import zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ROOT / "branding/logo/syntaxa-source.png"

# The glyph's bounding box in the 554x554 source, measured by flood-filling the
# white margin away from the image border. Everything outside this box inside
# the dark tile is pure black, so luminance is a clean alpha for the glyph.
GLYPH_BOX = (100, 100, 452, 452)

# Android adaptive icons: the foreground is a 108dp canvas and the visible
# circle is 66dp. Keep the mark inside that circle.
ADAPTIVE_GLYPH_FRACTION = 0.58

# Brand ground for the standalone icons: the mid-tone of the launcher's
# diagonal gradient in android/app/src/main/res/drawable/ic_launcher_background.xml.
BACKGROUND = (13, 17, 23)  # #0D1117

# Watermark/titlebar colours. One theme-agnostic letterpress has to read on
# both the dark and light editor grounds, so the brand blue is used at a
# translucent alpha rather than white or black.
WORKBENCH_MARK = (0, 122, 204)
WORKBENCH_ALPHA = 0.55
TITLEBAR_MARK = (230, 237, 243)

MIPMAPS = {
    "mdpi": 108,
    "hdpi": 144,
    "xhdpi": 216,
    "xxhdpi": 288,
    "xxxhdpi": 432,
}


# ---------------------------------------------------------------------------
# Minimal PNG codec (palette, grey and RGB/RGBA, 8 bit, non-interlaced)
# ---------------------------------------------------------------------------

def _chunks(data):
    pos = 8
    while pos < len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        yield data[pos + 4:pos + 8], data[pos + 8:pos + 8 + length]
        pos += length + 12


def read_png(path):
    data = path.read_bytes()
    width = height = ctype = None
    palette, trns, compressed = None, None, bytearray()
    for kind, body in _chunks(data):
        if kind == b"IHDR":
            width, height, depth, ctype, _, _, interlace = struct.unpack(">IIBBBBB", body)
            if depth != 8 or interlace != 0 or ctype not in (0, 2, 3, 4, 6):
                raise ValueError(f"unsupported PNG: {path}")
        elif kind == b"PLTE":
            palette = [tuple(body[i:i + 3]) for i in range(0, len(body), 3)]
        elif kind == b"tRNS":
            trns = body
        elif kind == b"IDAT":
            compressed.extend(body)
        elif kind == b"IEND":
            break
    raw = zlib.decompress(bytes(compressed))
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[ctype]
    stride = width * channels
    rows, previous, pos = [], bytearray(stride), 0
    for _ in range(height):
        filter_type = raw[pos]
        pos += 1
        row = bytearray(raw[pos:pos + stride])
        pos += stride
        for i in range(stride):
            left = row[i - channels] if i >= channels else 0
            up = previous[i]
            upper_left = previous[i - channels] if i >= channels else 0
            if filter_type == 1:
                row[i] = (row[i] + left) & 255
            elif filter_type == 2:
                row[i] = (row[i] + up) & 255
            elif filter_type == 3:
                row[i] = (row[i] + ((left + up) >> 1)) & 255
            elif filter_type == 4:
                p = left + up - upper_left
                pa, pb, pc = abs(p - left), abs(p - up), abs(p - upper_left)
                predictor = left if pa <= pb and pa <= pc else (up if pb <= pc else upper_left)
                row[i] = (row[i] + predictor) & 255
            elif filter_type != 0:
                raise ValueError(f"unknown PNG filter {filter_type}")
        rows.append(row)
        previous = row

    pixels = []
    for row in rows:
        out = []
        for x in range(width):
            if ctype == 3:
                index = row[x]
                r, g, b = palette[index]
                a = trns[index] if trns is not None and index < len(trns) else 255
            elif ctype == 0:
                value = row[x]
                r = g = b = value
                a = 0 if trns is not None and len(trns) >= 2 and struct.unpack(">H", trns[:2])[0] == value else 255
            elif ctype == 2:
                r, g, b = row[x * 3:x * 3 + 3]
                a = 0 if trns is not None and len(trns) >= 6 and (r, g, b) == struct.unpack(">HHH", trns[:6]) else 255
            elif ctype == 4:
                r = g = b = row[x * 2]
                a = row[x * 2 + 1]
            else:
                r, g, b, a = row[x * 4:x * 4 + 4]
            out.append((r, g, b, a))
        pixels.append(out)
    return width, height, pixels


def _chunk(kind, body):
    return (struct.pack(">I", len(body)) + kind + body
            + struct.pack(">I", zlib.crc32(kind + body) & 0xFFFFFFFF))


def write_png(path, width, height, rows):
    raw = bytearray()
    for row in rows:
        raw.append(0)
        for x in range(width):
            r, g, b, a = row[x]
            raw.extend((r & 255, g & 255, b & 255, a & 255))
    data = (b"\x89PNG\r\n\x1a\n"
            + _chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
            + _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + _chunk(b"IEND", b""))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def write_ico(path, source_png, size):
    """A single-image ICO; browsers pick the size they need and downscale."""
    png = pathlib.Path(source_png).read_bytes()
    header = struct.pack("<HHH", 0, 1, 1)
    entry = struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32, len(png), 22)
    pathlib.Path(path).write_bytes(header + entry + png)


# ---------------------------------------------------------------------------
# Glyph extraction and resampling
# ---------------------------------------------------------------------------

def glyph_alpha(source):
    """Turn the source mark into a white RGBA image with a transparent ground.

    The tile and the margin are both removed: inside GLYPH_BOX everything that
    is not artwork is pure black, so each pixel's luminance is its opacity.
    """
    sw, sh, pixels = read_png(source)
    x0, y0, x1, y1 = GLYPH_BOX
    if not (0 <= x0 < x1 <= sw and 0 <= y0 < y1 <= sh):
        raise ValueError("GLYPH_BOX is outside the source image")
    out = []
    for y in range(y0, y1):
        row = []
        for x in range(x0, x1):
            r, g, b, a = pixels[y][x]
            light = (299 * r + 587 * g + 114 * b) // 1000
            row.append((255, 255, 255, min(a, light)))
        out.append(row)
    return out


def resample(src, dst_width, dst_height):
    """Premultiplied box/bilinear resample; avoids dark halos on transparent edges."""
    src_height = len(src)
    src_width = len(src[0])
    scale_x = src_width / dst_width
    scale_y = src_height / dst_height
    out = []
    for dy in range(dst_height):
        row = []
        for dx in range(dst_width):
            if scale_x >= 1 and scale_y >= 1:
                left = int(dx * scale_x)
                right = max(left + 1, int((dx + 1) * scale_x))
                top = int(dy * scale_y)
                bottom = max(top + 1, int((dy + 1) * scale_y))
                total = [0, 0, 0, 0]
                for y in range(top, bottom):
                    for x in range(left, right):
                        r, g, b, a = src[y][x]
                        total[0] += r * a
                        total[1] += g * a
                        total[2] += b * a
                        total[3] += a
                count = max(1, (right - left) * (bottom - top))
                vals = [v / count for v in total]
            else:
                sx = (dx + 0.5) * scale_x - 0.5
                sy = (dy + 0.5) * scale_y - 0.5
                ix, iy = int(sx), int(sy)
                fx, fy = sx - ix, sy - iy
                vals = [0.0, 0.0, 0.0, 0.0]
                for oy in (0, 1):
                    for ox in (0, 1):
                        px = min(src_width - 1, max(0, ix + ox))
                        py = min(src_height - 1, max(0, iy + oy))
                        weight = (fx if ox else 1 - fx) * (fy if oy else 1 - fy)
                        r, g, b, a = src[py][px]
                        vals[0] += r * a * weight
                        vals[1] += g * a * weight
                        vals[2] += b * a * weight
                        vals[3] += a * weight
            alpha = vals[3]
            if alpha <= 0:
                row.append((0, 0, 0, 0))
            else:
                row.append(tuple(round(min(255, v / alpha)) for v in vals[:3]) + (round(min(255, alpha)),))
        out.append(row)
    return out


def centred(size, artwork, fraction, colour=None, alpha_scale=1.0):
    """Place a square artwork on a square canvas, optionally recoloured."""
    target = max(1, round(size * fraction))
    glyph = resample(artwork, target, target)
    canvas = [[(0, 0, 0, 0) for _ in range(size)] for _ in range(size)]
    inset = (size - target) // 2
    for y, row in enumerate(glyph):
        for x, (r, g, b, a) in enumerate(row):
            alpha = round(a * alpha_scale)
            if colour is not None:
                r, g, b = colour
            canvas[inset + y][inset + x] = (r, g, b, alpha)
    return canvas


def flatten(layer, ground):
    rows = []
    for row in layer:
        out = []
        for r, g, b, a in row:
            a /= 255
            out.append(tuple(round(c * a + gc * (1 - a)) for c, gc in zip((r, g, b), ground)) + (255,))
        rows.append(out)
    return rows


def base64_png(rows, size):
    import io
    buffer = io.BytesIO()
    raw = bytearray()
    for row in rows:
        raw.append(0)
        for pixel in row:
            raw.extend(pixel)
    buffer.write(b"\x89PNG\r\n\x1a\n")
    buffer.write(_chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)))
    buffer.write(_chunk(b"IDAT", zlib.compress(bytes(raw), 9)))
    buffer.write(_chunk(b"IEND", b""))
    return base64.b64encode(buffer.getvalue()).decode("ascii")


def svg_with_image(size, rows):
    encoded = base64_png(rows, size)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
            f'viewBox="0 0 {size} {size}"><image href="data:image/png;base64,{encoded}" '
            f'width="{size}" height="{size}"/></svg>\n')


def main():
    if not SOURCE.exists():
        sys.exit(f"source logo not found: {SOURCE}")
    glyph = glyph_alpha(SOURCE)

    for density, size in MIPMAPS.items():
        target = ROOT / "android/app/src/main/res" / f"mipmap-{density}" / "ic_launcher_foreground.png"
        write_png(target, size, size, centred(size, glyph, ADAPTIVE_GLYPH_FRACTION))
        print(f"  {target.relative_to(ROOT)}  {size}x{size}")

    for size in (192, 512):
        target = ROOT / "branding/server" / f"code-{size}.png"
        write_png(target, size, size,
                  flatten(centred(size, glyph, 0.62), BACKGROUND))
        print(f"  {target.relative_to(ROOT)}  {size}x{size}")

    icon_256 = flatten(centred(256, glyph, 0.62), BACKGROUND)
    staging = ROOT / "branding/server/.favicon-256.png"
    write_png(staging, 256, 256, icon_256)
    write_ico(ROOT / "branding/server/favicon.ico", staging, 256)
    staging.unlink()
    print("  branding/server/favicon.ico  multi-size")

    titlebar = centred(64, glyph, 0.74, TITLEBAR_MARK)
    (ROOT / "branding/workbench/code-icon.svg").write_text(svg_with_image(64, titlebar))
    print("  branding/workbench/code-icon.svg")

    watermark = centred(256, glyph, 0.74, WORKBENCH_MARK, WORKBENCH_ALPHA)
    (ROOT / "branding/workbench/letterpress.svg").write_text(svg_with_image(256, watermark))
    print("  branding/workbench/letterpress.svg")

    docs_icon = flatten(centred(512, glyph, 0.62), BACKGROUND)
    write_png(ROOT / "docs/logo/syntaxa.png", 512, 512, docs_icon)
    write_png(ROOT / "docs/logo/syntaxa.webp", 512, 512, docs_icon)
    print("  docs/logo/syntaxa.png and syntaxa.webp")


if __name__ == "__main__":
    main()
