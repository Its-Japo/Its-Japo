#!/usr/bin/env python3
"""
Build the CV in Spanish and English, in the style of joaquinpuente.dev.

Edit the text in data/es.json and data/en.json, then run:
    python3 build.py            # both languages
    python3 build.py es         # one language

Each language is built twice: dark (screen) and _Light (white paper, for
printing). Output goes to output/ (HTML for preview, PDF for sending).
Requires Google Chrome / Chromium for the PDF export.
"""

import html
import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "output")
ASSETS = os.path.join(ROOT, "assets")

BLOB = ("M90 170 C220 140 420 150 520 185 C575 205 590 260 585 340 C580 460 595 580 570 650 "
        "C550 705 490 715 400 712 C280 708 170 718 80 700 C30 690 15 640 18 560 C22 440 10 320 "
        "25 245 C35 195 55 175 90 170 Z")

ICONS = {
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/>',
    "github": '<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"/><path d="M9 18c-4.51 2-5-2-7-2"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
}

CSS = """
@font-face {
  font-family: "Bricolage Grotesque";
  src: url("../assets/BricolageGrotesque-Variable.ttf") format("truetype");
  font-weight: 200 800;
  font-stretch: 75% 100%;
}
@page { size: A4; margin: 0; }
:root {
  --void: #000; --ink: #150b11; --ink-2: #1f1119; --line: #33202b;
  --bone: #f6eef2; --dust: #b3a1ab; --magenta: #ff2d95; --ember: #ff7a1a;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body {
  background: #333; font-family: "Bricolage Grotesque", sans-serif;
  font-optical-sizing: auto; color: var(--bone); font-size: 9.6pt; line-height: 1.45;
  -webkit-font-smoothing: antialiased;
}
a { color: inherit; text-decoration: none; }

.page {
  position: relative; width: 210mm; height: 297mm; overflow: hidden;
  background: var(--void); margin: 0 auto 24px; page-break-after: always;
  display: grid; grid-template-columns: 70mm 1fr;
}
.page:last-child { page-break-after: auto; margin-bottom: 0; }
@media print { body { background: none; } .page { margin: 0; } }

/* Pools of light, the same two hues as the website */
.page::before {
  content: ""; position: absolute; inset: 0; pointer-events: none;
  background:
    radial-gradient(85mm 85mm at 8% 12%, rgb(255 45 149 / .22), transparent 70%),
    radial-gradient(95mm 80mm at 100% 100%, rgb(255 122 26 / .14), transparent 70%);
}
.page.second::before {
  background:
    radial-gradient(80mm 80mm at 0% 100%, rgb(255 45 149 / .16), transparent 70%),
    radial-gradient(90mm 80mm at 100% 0%, rgb(255 122 26 / .12), transparent 70%);
}

.side {
  position: relative; padding: 12mm 7mm 12mm 10mm;
  background: rgb(21 11 17 / .72); border-right: 1px solid var(--line);
}
.main { position: relative; padding: 11mm 12mm 12mm 9mm; }

.portrait { width: 100%; margin: -2mm 0 5mm; display: block; overflow: visible; }

h1 {
  font-size: 42pt; font-weight: 800; font-stretch: 75%; font-variation-settings: "opsz" 96;
  line-height: .86; letter-spacing: -.02em; text-transform: uppercase;
}
.role { margin-top: 4mm; font-size: 13pt; font-weight: 600; }
.degrees { margin-top: 1mm; color: var(--dust); font-size: 9.8pt; max-width: 110mm; }

h2 {
  font-size: 15pt; font-weight: 800; font-stretch: 80%; font-variation-settings: "opsz" 48;
  letter-spacing: -.01em; line-height: 1; margin: 0 0 3mm;
}
.side h2 { font-size: 12.5pt; margin-top: 6mm; }
.main h2 { margin-top: 6mm; }
.main .first, .side .first { margin-top: 0; }
.page.second { grid-template-columns: 1fr; }
.page.second .main { padding: 14mm 14mm 14mm 14mm; }
.page.second .main h2 { margin-top: 9mm; }
.page.second .main h2.first { margin-top: 0; }

.about { font-size: 10pt; line-height: 1.48; color: rgb(246 238 242 / .92); margin-top: 5mm; }

.contact { list-style: none; display: grid; gap: 2.1mm; font-size: 8.6pt; }
.contact li { display: flex; align-items: center; gap: 2.4mm; }
.contact svg { width: 3.6mm; height: 3.6mm; flex: none; stroke: var(--ember); }
.contact span { overflow-wrap: anywhere; }

.chips { display: flex; flex-wrap: wrap; gap: 1.5mm; list-style: none; }
.chips li { background: var(--ink-2); border-radius: 99px; padding: .7mm 2.6mm; font-size: 8.2pt; }

.plain { list-style: none; display: grid; gap: 1.4mm; font-size: 8.8pt; }
.plain li::before { content: ""; display: inline-block; width: 1.6mm; height: 1.6mm; border-radius: 50%; background: var(--ember); margin-right: 2.2mm; vertical-align: .25mm; }
.lang { list-style: none; display: grid; gap: 1.6mm; font-size: 9.2pt; }
.lang li { display: flex; justify-content: space-between; }
.lang em { font-style: normal; color: var(--dust); }

/* Timeline, as on the website */
.timeline { list-style: none; border-left: 1.5px solid var(--line); margin-left: 1mm; }
.timeline > li { position: relative; padding: 0 0 3.4mm 5.5mm; }
.timeline > li:last-child { padding-bottom: 0; }
.timeline > li::before {
  content: ""; position: absolute; left: -1.9mm; top: 1.1mm; width: 3.2mm; height: 3.2mm;
  border-radius: 50%; background: var(--ember); box-shadow: 0 0 0 1.2mm var(--void);
}
.timeline > li:first-child::before { background: var(--magenta); }
.head { display: flex; justify-content: space-between; align-items: baseline; gap: 4mm; }
.head h3 { font-size: 11pt; font-weight: 700; line-height: 1.25; }
.head h3 .tag { font-weight: 500; color: var(--magenta); font-size: 8.6pt; margin-left: 1.5mm; }
.dates { color: var(--dust); font-size: 8.6pt; white-space: nowrap; font-variant-numeric: tabular-nums; }
.sub { color: var(--dust); font-size: 9.2pt; margin-top: .3mm; }
.sum { margin-top: 1.4mm; color: rgb(246 238 242 / .9); }
.bul { margin: 1.4mm 0 0 4mm; color: rgb(246 238 242 / .9); }
.bul li { margin-top: .6mm; }
.bul li::marker { color: var(--ember); }

.certs { list-style: none; display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 4mm 7mm; }
.certs b { display: block; font-weight: 700; font-size: 9.8pt; line-height: 1.3; }
.certs span { color: var(--dust); font-size: 8.8pt; }

.refs { display: grid; grid-template-columns: 1fr 1fr; gap: 6mm; }
.ref { background: rgb(31 17 25 / .85); border-radius: 4mm; padding: 4mm 4.5mm; }
.ref b { font-size: 10.6pt; display: block; }
.ref .sub { margin-bottom: 2mm; }
.ref p { font-size: 8.8pt; overflow-wrap: anywhere; }
.ref p em { font-style: normal; color: var(--ember); }

.footer { position: absolute; bottom: 5mm; right: 12mm; font-size: 7.8pt; color: var(--dust); }
"""


def esc(s):
    return html.escape(str(s))


def icon(name):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def portrait_svg():
    return f"""<svg class="portrait" viewBox="0 0 600 720" role="img" aria-label="Portrait">
  <defs>
    <radialGradient id="mg" cx="30%" cy="22%" r="75%"><stop offset="0" stop-color="#ff2d95"/><stop offset=".55" stop-color="#ff2d95" stop-opacity=".35"/><stop offset="1" stop-color="#ff2d95" stop-opacity="0"/></radialGradient>
    <radialGradient id="eg" cx="82%" cy="92%" r="70%"><stop offset="0" stop-color="#ff7a1a"/><stop offset=".6" stop-color="#ff7a1a" stop-opacity=".25"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient>
    <clipPath id="clip"><path d="{BLOB}"/><rect x="0" y="-40" width="600" height="290"/></clipPath>
  </defs>
  <path d="{BLOB}" transform="translate(-18 22)" fill="none" stroke="#ff7a1a" stroke-width="3" stroke-opacity=".7"/>
  <path d="{BLOB}" fill="#1f1119"/><path d="{BLOB}" fill="url(#mg)"/><path d="{BLOB}" fill="url(#eg)"/>
  <image href="../assets/me-cutout.webp" x="0" y="16" width="600" height="704" preserveAspectRatio="xMidYMax meet" clip-path="url(#clip)"/>
</svg>"""


def parts(d):
    """HTML fragments shared by both themes."""
    L = d["labels"]

    contact = "".join(
        f'<li>{icon(c["icon"])}' +
        (f'<a href="{esc(c["href"])}"><span>{esc(c["text"])}</span></a>' if c.get("href") else f'<span>{esc(c["text"])}</span>') +
        "</li>"
        for c in d["contact"]
    )
    tech = "".join(f"<li>{esc(t)}</li>" for t in d["tech"])
    skills = "".join(f"<li>{esc(s)}</li>" for s in d["skills"])
    langs = "".join(f'<li>{esc(l["name"])}<em>{esc(l["level"])}</em></li>' for l in d["languages"])

    exp = ""
    for e in d["experience"]:
        tag = f'<span class="tag">{esc(e["tag"])}</span>' if e.get("tag") else ""
        bullets = ""
        if e.get("bullets"):
            bullets = '<ul class="bul">' + "".join(f"<li>{esc(b)}</li>" for b in e["bullets"]) + "</ul>"
        exp += (f'<li><div class="head"><h3>{esc(e["company"])}{tag}</h3>'
                f'<span class="dates">{esc(e["dates"])}</span></div>'
                f'<p class="sub">{esc(e["role"])}</p><p class="sum">{esc(e["summary"])}</p>{bullets}</li>')

    edu = "".join(
        f'<li><div class="head"><h3>{esc(e["degree"])}</h3><span class="dates">{esc(e["dates"])}</span></div>'
        f'<p class="sub">{esc(e["school"])}</p></li>'
        for e in d["education"]
    )
    certs = "".join(
        f'<li><b>{esc(c["name"])}</b><span>{esc(c["issuer"])}, {esc(c["year"])}</span></li>'
        for c in d["certifications"]
    )
    refs = ""
    for r in d["references"]:
        lines = ""
        if r.get("phone"):
            lines += f'<p><em>{esc(L["phone"])}</em> {esc(r["phone"])}</p>'
        if r.get("email"):
            lines += f'<p><em>{esc(L["email"])}</em> {esc(r["email"])}</p>'
        refs += (f'<div class="ref"><b>{esc(r["name"])}</b>'
                 f'<p class="sub">{esc(r["role"])}, {esc(r["company"])}</p>{lines}</div>')

    name = f'{esc(d["first_name"])}<br>{esc(d["last_name"])}'
    full = f'{d["first_name"]} {d["last_name"]}'
    return dict(contact=contact, tech=tech, skills=skills, langs=langs, exp=exp,
                edu=edu, certs=certs, refs=refs, name=name, full=full)


def render(d):
    p = parts(d)
    L = d["labels"]
    contact, tech, skills, langs, exp, edu, certs, refs, name, full = (
        p[k] for k in ("contact", "tech", "skills", "langs", "exp", "edu", "certs", "refs", "name", "full"))

    return f"""<!doctype html>
<html lang="{d['lang']}">
<head>
<meta charset="utf-8">
<title>{esc(full)} · CV</title>
<style>{CSS}</style>
</head>
<body>
<section class="page">
  <aside class="side">
    {portrait_svg()}
    <h2 class="first">{esc(L['contact'])}</h2>
    <ul class="contact">{contact}</ul>
    <h2>{esc(L['languages'])}</h2>
    <ul class="lang">{langs}</ul>
    <h2>{esc(L['tech'])}</h2>
    <ul class="chips">{tech}</ul>
    <h2>{esc(L['skills'])}</h2>
    <ul class="plain">{skills}</ul>
  </aside>
  <main class="main">
    <h1>{name}</h1>
    <p class="role">{esc(d['role'])}</p>
    <p class="degrees">{esc(d['degrees'])}</p>
    <p class="about">{esc(d['about'])}</p>
    <h2>{esc(L['experience'])}</h2>
    <ol class="timeline">{exp}</ol>
  </main>
  <p class="footer">{esc(full)}, {esc(L['page'])} 1/2</p>
</section>

<section class="page second">
  <main class="main">
    <h2 class="first">{esc(L['education'])}</h2>
    <ol class="timeline">{edu}</ol>
    <h2>{esc(L['certifications'])}</h2>
    <ul class="certs">{certs}</ul>
    <h2>{esc(L['references'])}</h2>
    <div class="refs">{refs}</div>
  </main>
  <p class="footer">{esc(full)}, {esc(L['page'])} 2/2</p>
</section>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Light (print-friendly) version: white paper, black lit band on top whose
# lower edge is the same irregular blob curve used in the document headers.
# ---------------------------------------------------------------------------

BAND_EDGE = [  # x from right to left, y in 0..100 (see docx_template/src/brand.py)
    ((1000, 18), (880, 0), (790, 70), (640, 66)),
    ((640, 66), (500, 62), (430, 12), (290, 30)),
    ((290, 30), (170, 46), (110, 100), (0, 88)),
]


def band_svg(height_mm, edge_top_mm, edge_depth_mm, uid):
    k = 1000 / 210  # viewBox units per mm
    H, top, depth = height_mm * k, edge_top_mm * k, edge_depth_mm * k
    y = lambda v: top + v / 100 * depth  # noqa: E731
    d = f"M0 0 L1000 0 L1000 {y(BAND_EDGE[0][0][1]):.1f}"
    for _, c1, c2, end in BAND_EDGE:
        d += f" C{c1[0]} {y(c1[1]):.1f} {c2[0]} {y(c2[1]):.1f} {end[0]} {y(end[1]):.1f}"
    d += " Z"
    edge = d.split(" C", 1)[1].rsplit(" Z", 1)[0]
    start = f"M1000 {y(BAND_EDGE[0][0][1]) + 14:.1f}"
    shifted = " ".join(
        f"C{c1[0]} {y(c1[1]) + 14:.1f} {c2[0]} {y(c2[1]) + 14:.1f} {end[0]} {y(end[1]) + 14:.1f}"
        for _, c1, c2, end in BAND_EDGE
    )
    return f"""<svg class="band" viewBox="0 0 1000 {H:.1f}" preserveAspectRatio="none" aria-hidden="true">
  <defs>
    <clipPath id="b{uid}"><path d="{d}"/></clipPath>
    <radialGradient id="m{uid}" cx="12%" cy="30%" r="45%"><stop offset="0" stop-color="#ff2d95" stop-opacity=".55"/><stop offset="1" stop-color="#ff2d95" stop-opacity="0"/></radialGradient>
    <radialGradient id="e{uid}" cx="96%" cy="85%" r="40%"><stop offset="0" stop-color="#ff7a1a" stop-opacity=".4"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient>
  </defs>
  <path d="{start} {shifted}" fill="none" stroke="#ff7a1a" stroke-width="2.4" stroke-opacity=".85"/>
  <g clip-path="url(#b{uid})">
    <rect width="1000" height="{H:.1f}" fill="#000"/>
    <rect width="1000" height="{H:.1f}" fill="url(#m{uid})"/>
    <rect width="1000" height="{H:.1f}" fill="url(#e{uid})"/>
  </g>
</svg>"""


CSS_LIGHT = """
@font-face {
  font-family: "Bricolage Grotesque";
  src: url("../assets/BricolageGrotesque-Variable.ttf") format("truetype");
  font-weight: 200 800;
  font-stretch: 75% 100%;
}
@page { size: A4; margin: 0; }
:root {
  --ink: #150b11; --body: #4a3c44; --muted: #74656d; --line: #eadfe4; --chip: #f6eef2;
  --bone: #f6eef2; --dust: #b3a1ab; --magenta: #c4126a; --ember: #ff7a1a;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body {
  background: #ccc; font-family: "Bricolage Grotesque", sans-serif; font-optical-sizing: auto;
  color: var(--body); font-size: 9.5pt; line-height: 1.45; -webkit-font-smoothing: antialiased;
}
a { color: inherit; text-decoration: none; }
.page {
  position: relative; width: 210mm; height: 297mm; overflow: hidden; background: #fff;
  margin: 0 auto 24px; page-break-after: always;
}
.page:last-child { page-break-after: auto; margin-bottom: 0; }
@media print { body { background: none; } .page { margin: 0; } }

.band { position: absolute; left: 0; top: 0; width: 100%; }
.page1 .band { height: 74mm; }
.page2 .band { height: 34mm; }

.hero { position: relative; height: 62mm; display: grid; grid-template-columns: 46mm 1fr; gap: 8mm; padding: 0 12mm 0 12mm; }
.portrait { width: 46mm; margin-top: 5mm; overflow: visible; display: block; }
.hero .text { color: var(--bone); padding-top: 10mm; }
h1 {
  font-size: 34pt; font-weight: 800; font-stretch: 75%; font-variation-settings: "opsz" 96;
  line-height: .86; letter-spacing: -.02em; text-transform: uppercase; color: var(--bone);
}
.role { margin-top: 3mm; font-size: 12pt; font-weight: 600; color: var(--bone); }
.degrees { margin-top: .6mm; color: var(--dust); font-size: 9pt; max-width: 130mm; }

.mini { position: relative; height: 26mm; display: flex; align-items: center; justify-content: space-between; padding: 0 14mm; color: var(--bone); }
.mini b { font-size: 20pt; font-weight: 800; font-stretch: 75%; font-variation-settings: "opsz" 96; text-transform: uppercase; letter-spacing: -.01em; }
.mini span { color: var(--dust); font-size: 9pt; }

.cols { display: grid; grid-template-columns: 58mm 1fr; gap: 9mm; padding: 5mm 12mm 0 12mm; }
.page2 .body { padding: 10mm 14mm 0; }
.cols aside { padding-top: 7mm; }  /* clears the deepest dip of the band edge */

h2 {
  font-size: 14pt; font-weight: 800; font-stretch: 80%; font-variation-settings: "opsz" 48;
  letter-spacing: -.01em; line-height: 1; color: var(--ink); margin: 6mm 0 3mm;
}
.first { margin-top: 0; }
aside h2 { font-size: 12pt; }

.about { font-size: 9.9pt; line-height: 1.48; color: var(--ink); margin-top: 1mm; }

.contact { list-style: none; display: grid; gap: 2mm; font-size: 8.6pt; color: var(--ink); }
.contact li { display: flex; align-items: center; gap: 2.4mm; }
.contact svg { width: 3.6mm; height: 3.6mm; flex: none; stroke: var(--magenta); }
.contact span { overflow-wrap: anywhere; }
.chips { display: flex; flex-wrap: wrap; gap: 1.4mm; list-style: none; }
.chips li { background: var(--chip); color: var(--ink); border-radius: 99px; padding: .6mm 2.5mm; font-size: 8.1pt; }
.plain { list-style: none; display: grid; gap: 1.3mm; font-size: 8.7pt; color: var(--ink); }
.plain li::before { content: ""; display: inline-block; width: 1.6mm; height: 1.6mm; border-radius: 50%; background: var(--ember); margin-right: 2.2mm; vertical-align: .25mm; }
.lang { list-style: none; display: grid; gap: 1.5mm; font-size: 9.1pt; color: var(--ink); }
.lang li { display: flex; justify-content: space-between; }
.lang em { font-style: normal; color: var(--muted); }

.timeline { list-style: none; border-left: 1.5px solid var(--line); margin-left: 1mm; }
.timeline > li { position: relative; padding: 0 0 3mm 5.5mm; }
.timeline > li:last-child { padding-bottom: 0; }
.timeline > li::before {
  content: ""; position: absolute; left: -1.9mm; top: 1.1mm; width: 3.2mm; height: 3.2mm;
  border-radius: 50%; background: var(--ember); box-shadow: 0 0 0 1.2mm #fff;
}
.timeline > li:first-child::before { background: #ff2d95; }
.head { display: flex; justify-content: space-between; align-items: baseline; gap: 4mm; }
.head h3 { font-size: 10.8pt; font-weight: 700; color: var(--ink); line-height: 1.25; }
.head h3 .tag { font-weight: 600; color: var(--magenta); font-size: 8.5pt; margin-left: 1.5mm; }
.dates { color: var(--muted); font-size: 8.5pt; white-space: nowrap; font-variant-numeric: tabular-nums; }
.sub { color: var(--muted); font-size: 9pt; margin-top: .3mm; }
.sum { margin-top: 1.2mm; }
.bul { margin: 1.2mm 0 0 4mm; }
.bul li { margin-top: .5mm; }
.bul li::marker { color: var(--ember); }

.certs { list-style: none; display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 4mm 7mm; }
.certs b { display: block; font-weight: 700; font-size: 9.7pt; color: var(--ink); line-height: 1.3; }
.certs span { color: var(--muted); font-size: 8.7pt; }
.refs { display: grid; grid-template-columns: 1fr 1fr; gap: 6mm; }
.ref { background: var(--chip); border-radius: 4mm; padding: 4mm 4.5mm; }
.ref b { font-size: 10.5pt; display: block; color: var(--ink); }
.ref .sub { margin-bottom: 2mm; }
.ref p { font-size: 8.7pt; overflow-wrap: anywhere; color: var(--ink); }
.ref p em { font-style: normal; color: var(--magenta); }
.page2 h2 { margin-top: 9mm; }
.page2 h2.first { margin-top: 0; }

.footer { position: absolute; bottom: 5mm; right: 12mm; font-size: 7.8pt; color: var(--muted); }
"""


def render_light(d):
    p = parts(d)
    L = d["labels"]
    full = p["full"]
    return f"""<!doctype html>
<html lang="{d['lang']}">
<head>
<meta charset="utf-8">
<title>{esc(full)} · CV</title>
<style>{CSS_LIGHT}</style>
</head>
<body>
<section class="page page1">
  {band_svg(74, 50, 22, "1")}
  <header class="hero">
    {portrait_svg()}
    <div class="text">
      <h1>{p['name']}</h1>
      <p class="role">{esc(d['role'])}</p>
      <p class="degrees">{esc(d['degrees'])}</p>
    </div>
  </header>
  <div class="cols">
    <aside>
      <h2 class="first">{esc(L['contact'])}</h2>
      <ul class="contact">{p['contact']}</ul>
      <h2>{esc(L['languages'])}</h2>
      <ul class="lang">{p['langs']}</ul>
      <h2>{esc(L['tech'])}</h2>
      <ul class="chips">{p['tech']}</ul>
      <h2>{esc(L['skills'])}</h2>
      <ul class="plain">{p['skills']}</ul>
    </aside>
    <main>
      <p class="about">{esc(d['about'])}</p>
      <h2>{esc(L['experience'])}</h2>
      <ol class="timeline">{p['exp']}</ol>
    </main>
  </div>
  <p class="footer">{esc(full)}, {esc(L['page'])} 1/2</p>
</section>

<section class="page page2">
  {band_svg(34, 20, 12, "2")}
  <header class="mini"><b>{esc(full)}</b><span>{esc(d['role'])}</span></header>
  <div class="body">
    <h2 class="first">{esc(L['education'])}</h2>
    <ol class="timeline">{p['edu']}</ol>
    <h2>{esc(L['certifications'])}</h2>
    <ul class="certs">{p['certs']}</ul>
    <h2>{esc(L['references'])}</h2>
    <div class="refs">{p['refs']}</div>
  </div>
  <p class="footer">{esc(full)}, {esc(L['page'])} 2/2</p>
</section>
</body>
</html>
"""


def chrome():
    for name in ("google-chrome-stable", "google-chrome", "chromium", "chromium-browser"):
        path = shutil.which(name)
        if path:
            return path
    sys.exit("Chrome/Chromium not found; the HTML is in output/ and can be printed to PDF by hand.")


THEMES = {"dark": (render, ""), "light": (render_light, "_Light")}


def build(lang, theme):
    with open(os.path.join(DATA, f"{lang}.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    os.makedirs(OUT, exist_ok=True)
    renderer, suffix = THEMES[theme]
    html_path = os.path.join(OUT, f"cv_{lang}_{theme}.html")
    with open(html_path, "w", encoding="utf-8") as fh:
        fh.write(renderer(data))
    pdf_path = os.path.join(OUT, data["file"].replace(".pdf", f"{suffix}.pdf"))
    subprocess.run(
        [chrome(), "--headless", "--disable-gpu", "--allow-file-access-from-files",
         "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", f"file://{html_path}"],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    print("built", pdf_path)


if __name__ == "__main__":
    for lang in (sys.argv[1:] or ["es", "en"]):
        for theme in THEMES:
            build(lang, theme)
