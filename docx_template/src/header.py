"""
Header generation for portfolio-styled DOCX templates.

A black band lit with fuchsia and orange, the name set in condensed
Bricolage Grotesque, and contact details on the right.
"""

import os
from PIL import Image, ImageDraw, ImageFont

from brand import (
    BONE, DUST, MAGENTA, EMBER, FONT_DISPLAY, FONT_REGULAR, blob_band,
)

# Header dimensions (in pixels, ~300 DPI across a Letter/A4 width)
DEFAULT_WIDTH = 2480
DEFAULT_HEIGHT = 700
# The band's irregular lower edge lives between these two heights
EDGE_TOP = 400
EDGE_DEPTH = 270

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SRC_DIR)
FONTS_DIR = os.path.join(SRC_DIR, "fonts")
OUTPUT_DIR = os.path.join(ROOT_DIR, "output")


def create_lit_band(width=DEFAULT_WIDTH, height=DEFAULT_HEIGHT):
    """
    Black band with a fuchsia pool behind the name and orange on the far right.
    Its lower edge is an irregular blob curve instead of a straight line.
    """
    return blob_band(
        (width, height),
        [
            ((int(width * 0.12), int(height * 0.30)), (int(width * 0.45), int(height * 1.4)), MAGENTA, 0.42),
            ((int(width * 0.95), int(height * 0.80)), (int(width * 0.38), int(height * 1.2)), EMBER, 0.30),
        ],
        edge_top=EDGE_TOP * height // DEFAULT_HEIGHT,
        edge_depth=EDGE_DEPTH * height // DEFAULT_HEIGHT,
    )


def add_header_text(img, contact_info, first_name="Joaquin", last_name="Puente"):
    draw = ImageDraw.Draw(img)
    margin = 160

    name_font = ImageFont.truetype(FONT_DISPLAY, 150)
    contact_font = ImageFont.truetype(FONT_REGULAR, 40)

    # Name, two stacked lines, left aligned
    first, last = first_name.upper(), last_name.upper()
    line_h = 132
    band_h = EDGE_TOP * img.height // DEFAULT_HEIGHT  # text stays above the curve
    top = (band_h - line_h * 2) // 2 + 6
    draw.text((margin, top), first, fill=BONE, font=name_font)
    draw.text((margin, top + line_h), last, fill=BONE, font=name_font)

    # Contact details, right aligned, vertically centred
    spacing = 62
    block_h = spacing * (len(contact_info) - 1) + 40
    y = (band_h - block_h) // 2 + 10
    for line in contact_info:
        w = draw.textlength(line, font=contact_font)
        draw.text((img.width - margin - w, y), line, fill=DUST if ":" in line else BONE, font=contact_font)
        y += spacing

    return img


def generate_header_image(
    contact_info,
    first_name="Joaquin",
    last_name="Puente",
    width=DEFAULT_WIDTH,
    height=DEFAULT_HEIGHT,
    output_path=None,
):
    img = create_lit_band(width, height)
    img = add_header_text(img, contact_info, first_name, last_name)
    if output_path:
        img.save(output_path, "PNG")
        print(f"Header image saved to: {output_path}")
    return img
