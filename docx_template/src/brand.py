"""
Shared brand drawing for documents and the email signature.

Mirrors the portfolio (joaquinpuente.dev): true black, fuchsia and orange
light, Bricolage Grotesque, and the portrait set inside an irregular blob
with the head breaking out of its top edge.
"""

import os
from PIL import Image, ImageDraw, ImageFilter, ImageChops

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
FONTS_DIR = os.path.join(SRC_DIR, "fonts")
ASSETS_DIR = os.path.join(SRC_DIR, "assets")

# Palette (same tokens as portfolio/src/index.css)
VOID = (0, 0, 0)
INK = (21, 11, 17)
INK_2 = (31, 17, 25)
LINE = (51, 32, 43)
BONE = (246, 238, 242)
DUST = (179, 161, 171)
MAGENTA = (255, 45, 149)
EMBER = (255, 122, 26)
# Deeper magenta for text on white paper (keeps contrast >= 4.5:1)
MAGENTA_INK = (196, 18, 106)

FONT_REGULAR = os.path.join(FONTS_DIR, "BricolageGrotesque-Regular.ttf")
FONT_SEMIBOLD = os.path.join(FONTS_DIR, "BricolageGrotesque-SemiBold.ttf")
FONT_BOLD = os.path.join(FONTS_DIR, "BricolageGrotesque-Bold.ttf")
FONT_DISPLAY = os.path.join(FONTS_DIR, "BricolageGrotesque-DisplayCondensed.ttf")

# Background-removed portrait (shared with the portfolio)
PORTRAIT = os.path.join(ASSETS_DIR, "me-cutout.png")

# The portfolio blob, in a 600x720 coordinate space (see PortraitBlob.tsx)
BLOB_VIEWBOX = (600, 720)
BLOB_PATH = [
    ((90, 170), (220, 140), (420, 150), (520, 185)),
    ((520, 185), (575, 205), (590, 260), (585, 340)),
    ((585, 340), (580, 460), (595, 580), (570, 650)),
    ((570, 650), (550, 705), (490, 715), (400, 712)),
    ((400, 712), (280, 708), (170, 718), (80, 700)),
    ((80, 700), (30, 690), (15, 640), (18, 560)),
    ((18, 560), (22, 440), (10, 320), (25, 245)),
    ((25, 245), (35, 195), (55, 175), (90, 170)),
]


def _bezier(p0, p1, p2, p3, steps=40):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        u = 1 - t
        x = u**3 * p0[0] + 3 * u**2 * t * p1[0] + 3 * u * t**2 * p2[0] + t**3 * p3[0]
        y = u**3 * p0[1] + 3 * u**2 * t * p1[1] + 3 * u * t**2 * p2[1] + t**3 * p3[1]
        pts.append((x, y))
    return pts


def blob_polygon(scale_x, scale_y, offset=(0, 0)):
    pts = []
    for seg in BLOB_PATH:
        pts.extend(_bezier(*seg))
    return [(offset[0] + x * scale_x, offset[1] + y * scale_y) for x, y in pts]


def glow(size, center, radius, color, opacity):
    """A soft pool of light as an RGBA layer."""
    w, h = size
    layer = Image.new("RGBA", size, (*color, 0))
    mask = Image.new("L", size, 0)
    d = ImageDraw.Draw(mask)
    cx, cy = center
    rx, ry = radius if isinstance(radius, tuple) else (radius, radius)
    d.ellipse([cx - rx * 0.55, cy - ry * 0.55, cx + rx * 0.55, cy + ry * 0.55], fill=int(255 * opacity))
    mask = mask.filter(ImageFilter.GaussianBlur(max(rx, ry) * 0.45))
    layer.putalpha(mask)
    return layer


def lit_background(size, lights, base=VOID):
    """Black surface with pools of fuchsia/orange light.

    lights: list of (center, radius, color, opacity)
    """
    img = Image.new("RGBA", size, (*base, 255))
    for center, radius, color, opacity in lights:
        img = Image.alpha_composite(img, glow(size, center, radius, color, opacity))
    return img


def portrait_blob(width, supersample=2, outline=True):
    """
    Render the portfolio portrait: cut-out photo inside the lit blob, head
    breaking out above it. Returns an RGBA image (transparent background).
    """
    vw, vh = BLOB_VIEWBOX
    pad = int(width * 0.06)  # room for the offset outline
    W = (width + pad * 2) * supersample
    s = (width * supersample) / vw
    H = int(vh * s) + pad * 2 * supersample
    off = (pad * supersample, pad * supersample)

    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    # Offset outline echo
    if outline:
        line = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        poly = blob_polygon(s, s, (off[0] - 18 * s, off[1] + 22 * s))
        ImageDraw.Draw(line).line(poly + [poly[0]], fill=(*EMBER, 190), width=max(2, int(2 * s)))
        canvas = Image.alpha_composite(canvas, line)

    # Blob mask
    blob_mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(blob_mask).polygon(blob_polygon(s, s, off), fill=255)

    # Lit fill: ink base + magenta upper-left + ember lower-right
    bw, bh = int(vw * s), int(vh * s)
    fill = lit_background(
        (W, H),
        [
            ((off[0] + bw * 0.28, off[1] + bh * 0.30), (bw * 0.95, bh * 0.75), MAGENTA, 1.0),
            ((off[0] + bw * 0.85, off[1] + bh * 0.95), (bw * 0.8, bh * 0.6), EMBER, 0.95),
        ],
        base=INK_2,
    )
    fill.putalpha(blob_mask)
    canvas = Image.alpha_composite(canvas, fill)

    # Photo, clipped to blob ∪ area above the blob's top edge
    photo = Image.open(PORTRAIT).convert("RGBA")
    pw = int(vw * s)
    ph = int(photo.height * pw / photo.width)
    photo = photo.resize((pw, ph), Image.LANCZOS)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    py = off[1] + int(vh * s) - ph  # bottom-aligned, like the SVG
    layer.paste(photo, (off[0], py), photo)
    clip = blob_mask.copy()
    ImageDraw.Draw(clip).rectangle([0, 0, W, off[1] + int(250 * s)], fill=255)
    layer.putalpha(ImageChops.multiply(layer.getchannel("A"), clip))
    canvas = Image.alpha_composite(canvas, layer)

    # Trim empty space above the head
    bbox = canvas.getbbox()
    canvas = canvas.crop((0, bbox[1], W, H))
    if supersample > 1:
        canvas = canvas.resize((canvas.width // supersample, canvas.height // supersample), Image.LANCZOS)
    return canvas


# Irregular bottom edge for black bands that meet white paper, in a
# 1000 x 100 space (x from right to left). Same soft, uneven rhythm as the blob.
BAND_EDGE = [
    ((1000, 18), (880, 0), (790, 70), (640, 66)),
    ((640, 66), (500, 62), (430, 12), (290, 30)),
    ((290, 30), (170, 46), (110, 100), (0, 88)),
]


def band_edge_points(width, top, depth):
    """Sample the band's bottom edge, mapped into [top, top + depth] pixels."""
    pts = []
    for seg in BAND_EDGE:
        pts.extend(_bezier(*seg, steps=60))
    return [(x / 1000 * width, top + y / 100 * depth) for x, y in pts]


def blob_band(size, lights, edge_top, edge_depth, outline=True, paper=(255, 255, 255), supersample=2):
    """
    Black band lit with colour whose lower edge is an irregular curve,
    sitting on paper. Returns RGB.
    """
    w, h = size
    W, H = w * supersample, h * supersample
    scaled = [((cx * supersample, cy * supersample),
               (r[0] * supersample, r[1] * supersample) if isinstance(r, tuple) else r * supersample,
               c, o) for (cx, cy), r, c, o in lights]
    lit = lit_background((W, H), scaled)

    edge = band_edge_points(W, edge_top * supersample, edge_depth * supersample)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon([(W, 0), *edge, (0, 0)], fill=255)

    out = Image.new("RGBA", (W, H), (*paper, 255))
    if outline:
        line = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        shifted = [(x, y + 16 * supersample) for x, y in edge]
        ImageDraw.Draw(line).line(shifted, fill=(*EMBER, 200), width=3 * supersample, joint="curve")
        out = Image.alpha_composite(out, line)
    lit.putalpha(mask)
    out = Image.alpha_composite(out, lit)
    return out.resize((w, h), Image.LANCZOS).convert("RGB")
