#!/usr/bin/env python3
"""
Generate the email signature (dark and light) in the portfolio's style.

Writes, into ../email-signature/:
  assets/profile_photo-<v>.png             portrait inside the lit blob (@2x)
  assets/signature_background-<v>.png      black with fuchsia/orange light
  assets/signature_background_light-<v>.png
  assets/linkedin_ink-<v>.png, github_ink-<v>.png   dark icons (light version)

  signature_dark.html, signature_light.html, index.html
  assets/signature_dark-<v>.png, signature_light-<v>.png   whole signature as
      one image (@2x), for Outlook mobile and other clients without HTML
  signature.txt                            plain-text fallback

<v> is ASSET_VERSION; bump it whenever an image changes.
Rendering the PNGs needs Google Chrome / Chromium.

Usage: python generate_signature.py
"""

import os
import shutil
import subprocess
import sys
import tempfile

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT_DIR, "src"))

from PIL import Image  # noqa: E402
from brand import MAGENTA, EMBER, lit_background, portrait_blob  # noqa: E402

SIG_DIR = os.path.join(os.path.dirname(ROOT_DIR), "email-signature")
ASSETS = os.path.join(SIG_DIR, "assets")
ASSET_URL = "https://www.joaquinpuente.dev/email/assets"

PERSON = {
    "name": "Joaquin Puente",
    "title": "Full Stack Software Engineer",
    "email": "joaquin.puenteg@outlook.com",
    "phone": "+502 5882-2503",
    "phone_href": "+50258822503",
    "web": "www.joaquinpuente.dev",
    "linkedin": "https://www.linkedin.com/in/joaquin-puente/",
    "github": "https://github.com/Its-Japo",
}

WIDTH, HEIGHT = 600, 190
SCALE = 2  # retina
# Bump when images change: assets are cached as immutable for a year
ASSET_VERSION = "v2"

THEMES = {
    "dark": {
        "background": f"signature_background-{ASSET_VERSION}.png",
        "bg": "#000000",
        "name": "#f6eef2",
        "title": "#b3a1ab",
        "text": "#f6eef2",
        "label": "#ff2d95",
        "icons": ("linkedin_white.png", "github_white.png"),
    },
    "light": {
        "background": f"signature_background_light-{ASSET_VERSION}.png",
        "bg": "#ffffff",
        "name": "#150b11",
        "title": "#4a3c44",
        "text": "#150b11",
        "label": "#c4126a",
        "icons": (f"linkedin_ink-{ASSET_VERSION}.png", f"github_ink-{ASSET_VERSION}.png"),
    },
}

FONT_STACK = "'Bricolage Grotesque', 'Segoe UI', Arial, Helvetica, sans-serif"


def build_assets():
    os.makedirs(ASSETS, exist_ok=True)
    w, h = WIDTH * SCALE, HEIGHT * SCALE

    dark = lit_background((w, h), [
        ((int(w * 0.12), int(h * 0.55)), (int(w * 0.40), int(h * 1.5)), MAGENTA, 0.50),
        ((int(w * 0.98), int(h * 1.0)), (int(w * 0.35), int(h * 1.3)), EMBER, 0.30),
    ])
    dark.convert("RGB").save(os.path.join(ASSETS, THEMES["dark"]["background"]), optimize=True)

    light = lit_background((w, h), [
        ((int(w * 0.12), int(h * 0.55)), (int(w * 0.40), int(h * 1.5)), MAGENTA, 0.12),
        ((int(w * 0.98), int(h * 1.0)), (int(w * 0.35), int(h * 1.3)), EMBER, 0.10),
    ], base=(255, 255, 255))
    light.convert("RGB").save(os.path.join(ASSETS, THEMES["light"]["background"]), optimize=True)

    portrait = portrait_blob(132 * SCALE, supersample=2, outline=False)
    portrait.save(os.path.join(ASSETS, f"profile_photo-{ASSET_VERSION}.png"), optimize=True)

    # Dark copies of the white social icons for the light signature
    for white, ink in (("linkedin_white.png", f"linkedin_ink-{ASSET_VERSION}.png"), ("github_white.png", f"github_ink-{ASSET_VERSION}.png")):
        icon = Image.open(os.path.join(ASSETS, white)).convert("RGBA")
        solid = Image.new("RGBA", icon.size, (21, 11, 17, 255))
        solid.putalpha(icon.getchannel("A"))
        solid.save(os.path.join(ASSETS, ink), optimize=True)

    return portrait.size


def signature_html(theme_name, photo_size):
    t = THEMES[theme_name]
    p = PERSON
    pw = photo_size[0] // SCALE
    ph = photo_size[1] // SCALE
    li, gh = t["icons"]
    link = f"color: {t['text']}; text-decoration: none;"
    label = f"color: {t['label']}; font-weight: 700;"

    return f"""<!-- {theme_name.title()} Email Signature - Copy everything below -->
<table cellpadding="0" cellspacing="0" border="0" style="font-family: {FONT_STACK}; width: {WIDTH}px; border-radius: 16px; overflow: hidden;">
  <tr>
    <td style="padding: 0;">
      <table cellpadding="0" cellspacing="0" border="0" bgcolor="{t['bg']}" style="width: 100%; background-color: {t['bg']}; background-image: url('{ASSET_URL}/{t['background']}'); background-size: cover; background-position: center; border-radius: 16px;">
        <tr>
          <td style="padding: 18px 26px 18px 18px;">
            <table cellpadding="0" cellspacing="0" border="0" style="width: 100%;">
              <tr>
                <!-- Portrait in the blob -->
                <td style="width: {pw}px; vertical-align: bottom; padding-right: 20px;">
                  <img src="{ASSET_URL}/profile_photo-{ASSET_VERSION}.png" alt="{p['name']}" width="{pw}" height="{ph}" style="display: block; width: {pw}px; height: {ph}px;">
                </td>

                <!-- Name, role, contact -->
                <td style="vertical-align: middle;">
                  <p style="margin: 0; font-family: {FONT_STACK}; font-size: 26px; font-weight: 800; letter-spacing: -0.02em; line-height: 1.05; color: {t['name']};">{p['name']}</p>
                  <p style="margin: 4px 0 14px 0; font-size: 14px; color: {t['title']};">{p['title']}</p>
                  <table cellpadding="0" cellspacing="0" border="0" style="font-size: 13px; line-height: 1.6; color: {t['text']};">
                    <tr><td><span style="{label}">Email</span>&nbsp;&nbsp;<a href="mailto:{p['email']}" style="{link}">{p['email']}</a></td></tr>
                    <tr><td><span style="{label}">Phone</span>&nbsp;&nbsp;<a href="tel:{p['phone_href']}" style="{link}">{p['phone']}</a></td></tr>
                    <tr><td><span style="{label}">Web</span>&nbsp;&nbsp;<a href="https://{p['web']}" style="{link}">{p['web']}</a></td></tr>
                  </table>
                </td>

                <!-- Social -->
                <td style="vertical-align: middle; text-align: right; width: 26px;">
                  <a href="{p['linkedin']}" style="text-decoration: none;"><img src="{ASSET_URL}/{li}" alt="LinkedIn" width="22" height="22" style="display: block; margin-bottom: 10px;"></a>
                  <a href="{p['github']}" style="text-decoration: none;"><img src="{ASSET_URL}/{gh}" alt="GitHub" width="22" height="22" style="display: block;"></a>
                </td>
              </tr>
            </table>
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
<!-- {theme_name.title()} Email Signature End -->
"""


def index_html(dark, light):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Email Signature · Joaquin Puente</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,300..800&display=swap" rel="stylesheet">
  <style>
    :root {{ color-scheme: dark; }}
    body {{ margin: 0; padding: 48px 16px; background: #000; color: #f6eef2; font-family: 'Bricolage Grotesque', Arial, sans-serif; }}
    .container {{ max-width: 680px; margin: 0 auto; }}
    h1 {{ font-size: 48px; font-variation-settings: "wdth" 80; font-weight: 800; letter-spacing: -0.02em; margin: 0 0 8px; }}
    h2 {{ font-size: 22px; margin: 48px 0 16px; }}
    p.lead {{ color: #b3a1ab; margin: 0 0 16px; font-size: 18px; }}
    .stage {{ padding: 24px; border-radius: 16px; overflow-x: auto; }}
    .stage.dark {{ background: #150b11; }}
    .stage.light {{ background: #ffffff; }}
    button {{ margin-top: 14px; background: #ff2d95; color: #000; border: 0; padding: 10px 20px; border-radius: 999px; font: inherit; font-weight: 700; cursor: pointer; }}
    button:hover {{ background: #ff7a1a; }}
    button:focus-visible {{ outline: 2px solid #ff7a1a; outline-offset: 3px; }}
    ol {{ color: #b3a1ab; line-height: 1.8; padding-left: 20px; }}
    .downloads {{ display: flex; flex-wrap: wrap; gap: 12px; }}
    .downloads a {{ color: #f6eef2; border: 1px solid rgb(246 238 242 / .3); border-radius: 999px; padding: 10px 18px; text-decoration: none; font-weight: 600; }}
    .downloads a:hover {{ border-color: #ff7a1a; color: #ff7a1a; }}
    .downloads a:focus-visible {{ outline: 2px solid #ff7a1a; outline-offset: 3px; }}
  </style>
</head>
<body>
  <div class="container">
    <h1>Email signature</h1>
    <p class="lead">Pick a version, copy it, and paste it into your email client's signature settings.</p>

    <h2>Dark</h2>
    <div class="stage dark" id="dark-signature">
{dark}
    </div>
    <button type="button" onclick="copySignature('dark-signature', this)">Copy dark signature</button>

    <h2>Light</h2>
    <div class="stage light" id="light-signature">
{light}
    </div>
    <button type="button" onclick="copySignature('light-signature', this)">Copy light signature</button>

    <h2>How to install it</h2>
    <ol>
      <li>Click a copy button above.</li>
      <li>Open your email client's signature settings (Gmail: Settings, See all settings, Signature. Outlook: Settings, Mail, Compose and reply).</li>
      <li>Paste with Ctrl+V (Cmd+V on Mac) and save.</li>
    </ol>

    <h2>On your phone (Outlook mobile)</h2>
    <p class="lead">Outlook for iOS and Android doesn't keep HTML signatures, so use the signature as an image, with your contact details as text underneath so they stay tappable.</p>
    <p class="downloads">
      <a href="{ASSET_URL}/signature_dark-{ASSET_VERSION}.png" download>Download dark image</a>
      <a href="{ASSET_URL}/signature_light-{ASSET_VERSION}.png" download>Download light image</a>
      <a href="signature.txt" download>Download text version</a>
    </p>
    <ol>
      <li>Save the image to OneDrive (or your phone).</li>
      <li>In Outlook mobile, open Settings, Signature, and insert the image.</li>
      <li>Below it, paste the lines from the text version.</li>
    </ol>
  </div>
  <script>
    async function copySignature(id, button) {{
      const html = document.getElementById(id).innerHTML;
      const label = button.textContent;
      try {{
        await navigator.clipboard.write([new ClipboardItem({{
          'text/html': new Blob([html], {{ type: 'text/html' }}),
          'text/plain': new Blob([document.getElementById(id).innerText], {{ type: 'text/plain' }})
        }})]);
        button.textContent = 'Copied';
      }} catch (e) {{
        const range = document.createRange();
        range.selectNode(document.getElementById(id));
        getSelection().removeAllRanges();
        getSelection().addRange(range);
        document.execCommand('copy');
        getSelection().removeAllRanges();
        button.textContent = 'Copied';
      }}
      setTimeout(() => (button.textContent = label), 2000);
    }}
  </script>
</body>
</html>
"""


FONT_FILE = os.path.join(ROOT_DIR, "src", "fonts", "BricolageGrotesque-Variable.ttf")


def render_png(signature, out_path):
    """
    Screenshot one signature with headless Chrome at 2x, using the local
    assets and font, and trim it to the signature's own (rounded) edges.
    """
    chrome = next((shutil.which(n) for n in ("google-chrome-stable", "google-chrome", "chromium", "chromium-browser")
                   if shutil.which(n)), None)
    if not chrome:
        print("Chrome not found; skipped", os.path.basename(out_path))
        return
    local = signature.replace(ASSET_URL, "file://" + ASSETS)
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: "Bricolage Grotesque"; src: url("file://{FONT_FILE}"); font-weight: 200 800; font-stretch: 75% 100%; }}
html, body {{ margin: 0; background: transparent; }}
</style></head><body>{local}</body></html>"""
    with tempfile.TemporaryDirectory() as tmp:
        html_path = os.path.join(tmp, "sig.html")
        shot = os.path.join(tmp, "sig.png")
        with open(html_path, "w", encoding="utf-8") as fh:
            fh.write(page)
        subprocess.run(
            [chrome, "--headless", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
             "--force-device-scale-factor=2", f"--window-size={WIDTH},400",
             "--default-background-color=00000000", "--virtual-time-budget=3000",
             f"--screenshot={shot}", f"file://{html_path}"],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        img = Image.open(shot).convert("RGBA")
        img.crop(img.getchannel("A").getbbox()).save(out_path, optimize=True)
    print("rendered", os.path.basename(out_path))


def signature_text():
    p = PERSON
    return (f"{p['name']}\n{p['title']}\n\n"
            f"Email: {p['email']}\nPhone: {p['phone']}\nWeb: {p['web']}\n"
            f"LinkedIn: {p['linkedin']}\nGitHub: {p['github']}\n")


if __name__ == "__main__":
    size = build_assets()
    dark = signature_html("dark", size)
    light = signature_html("light", size)
    for name, html in (("signature_dark.html", dark), ("signature_light.html", light), ("index.html", index_html(dark, light))):
        with open(os.path.join(SIG_DIR, name), "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", name)
    for theme, html in (("dark", dark), ("light", light)):
        render_png(html, os.path.join(ASSETS, f"signature_{theme}-{ASSET_VERSION}.png"))
    with open(os.path.join(SIG_DIR, "signature.txt"), "w", encoding="utf-8") as fh:
        fh.write(signature_text())
    print("wrote signature.txt")
