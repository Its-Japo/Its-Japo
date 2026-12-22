#!/usr/bin/env python3
"""
Generate white social icons for email signature.
"""

import os
import urllib.request
from PIL import Image

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
EMAIL_ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "email-signature", "assets")

def download_and_invert_icon(url, output_name):
    """Download an icon and create a white version."""
    # Download the icon
    temp_path = os.path.join(OUTPUT_DIR, f"temp_{output_name}")
    urllib.request.urlretrieve(url, temp_path)

    # Open and convert to white
    img = Image.open(temp_path).convert("RGBA")

    # Create white version - invert all non-transparent pixels to white
    pixels = img.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = pixels[x, y]
            if a > 0:  # If pixel is not transparent
                # Make it white while preserving alpha
                pixels[x, y] = (255, 255, 255, a)

    # Save to both output locations
    output_path = os.path.join(OUTPUT_DIR, output_name)
    img.save(output_path, "PNG")
    print(f"Saved: {output_path}")

    email_path = os.path.join(EMAIL_ASSETS_DIR, output_name)
    img.save(email_path, "PNG")
    print(f"Saved: {email_path}")

    # Clean up temp file
    os.remove(temp_path)

if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(EMAIL_ASSETS_DIR, exist_ok=True)

    # Download and create white versions
    icons = [
        ("https://cdn-icons-png.flaticon.com/128/61/61109.png", "linkedin_white.png"),
        ("https://cdn-icons-png.flaticon.com/128/25/25231.png", "github_white.png"),
    ]

    for url, name in icons:
        try:
            download_and_invert_icon(url, name)
        except Exception as e:
            print(f"Error processing {name}: {e}")
