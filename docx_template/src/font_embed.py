"""
Embed TrueType fonts into a saved .docx so it renders correctly on machines
that do not have the font installed (clients, Word Online, Google Docs).

python-docx cannot add font parts, so this post-processes the saved package:
adds word/fonts/*.ttf, wires them through word/fontTable.xml(.rels) and turns
on <w:embedTrueTypeFonts/> in word/settings.xml.
"""

import os
import shutil
import zipfile

FONT_CONTENT_TYPE = "application/x-font-ttf"
FONT_REL_TYPE = ("http://schemas.openxmlformats.org/officeDocument/2006/"
                 "relationships/font")
NULL_FONT_KEY = "{00000000-0000-0000-0000-000000000000}"

# Word only honours these two slots for a plain family
EMBED_TAGS = {"regular": "w:embedRegular", "bold": "w:embedBold"}


def _add_ttf_content_type(xml):
    if 'Extension="ttf"' in xml:
        return xml
    default = f'<Default Extension="ttf" ContentType="{FONT_CONTENT_TYPE}"/>'
    return xml.replace('<Default Extension="xml"', default + '<Default Extension="xml"', 1)


def _enable_font_embedding(xml):
    """Insert <w:embedTrueTypeFonts/> in its schema-mandated position."""
    if '<w:embedTrueTypeFonts' in xml:
        return xml

    tag = '<w:embedTrueTypeFonts/>'
    # CT_Settings is a sequence: embedTrueTypeFonts sits after w:zoom and
    # before all of these, so inserting ahead of the first one found is valid.
    for anchor in ('<w:proofState', '<w:defaultTabStop', '<w:characterSpacingControl',
                   '<w:compat', '<w:rsids'):
        if anchor in xml:
            return xml.replace(anchor, tag + anchor, 1)
    return xml


def _font_table_entry(family, slots, rel_ids):
    embeds = ''.join(
        f'<{EMBED_TAGS[slot]} w:fontKey="{NULL_FONT_KEY}" '
        f'r:id="{rel_ids[slot]}" w:subsetted="0"/>'
        for slot in slots
    )
    return f'<w:font w:name="{family}">{embeds}</w:font>'


def _relationships(rel_targets):
    rels = ''.join(
        f'<Relationship Id="{rel_id}" Type="{FONT_REL_TYPE}" Target="{target}"/>'
        for rel_id, target in rel_targets
    )
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/'
        f'relationships">{rels}</Relationships>'
    )


def embed_fonts(docx_path, families):
    """
    Embed fonts into an existing .docx, rewriting it in place.

    Args:
        docx_path: Path to the saved document
        families: Dict of {family_name: {'regular': ttf_path, 'bold': ttf_path}}.
                  Missing or non-existent files are skipped silently.
    """
    resolved = {}
    for family, slots in families.items():
        available = {
            slot: path for slot, path in slots.items()
            if slot in EMBED_TAGS and path and os.path.exists(path)
        }
        if available:
            resolved[family] = available

    if not resolved:
        return docx_path

    font_parts = {}     # zip name -> bytes
    rel_targets = []    # (rId, target relative to word/)
    entries = []

    counter = 0
    for family, slots in resolved.items():
        rel_ids = {}
        for slot in ('regular', 'bold'):
            if slot not in slots:
                continue
            counter += 1
            rel_id = f'rIdFont{counter}'
            name = f'{family}-{slot}.ttf'
            rel_ids[slot] = rel_id
            rel_targets.append((rel_id, f'fonts/{name}'))
            with open(slots[slot], 'rb') as handle:
                font_parts[f'word/fonts/{name}'] = handle.read()
        entries.append(_font_table_entry(family, [s for s in ('regular', 'bold') if s in rel_ids], rel_ids))

    rels_xml = _relationships(rel_targets)
    tmp_path = docx_path + '.tmp'

    with zipfile.ZipFile(docx_path) as source:
        items = [(item, source.read(item.filename)) for item in source.infolist()]

    with zipfile.ZipFile(tmp_path, 'w', zipfile.ZIP_DEFLATED) as target:
        for item, data in items:
            name = item.filename
            if name in font_parts or name == 'word/_rels/fontTable.xml.rels':
                continue  # replaced below
            if name == '[Content_Types].xml':
                data = _add_ttf_content_type(data.decode('utf-8')).encode('utf-8')
            elif name == 'word/settings.xml':
                data = _enable_font_embedding(data.decode('utf-8')).encode('utf-8')
            elif name == 'word/fontTable.xml':
                xml = data.decode('utf-8')
                data = xml.replace('</w:fonts>', ''.join(entries) + '</w:fonts>').encode('utf-8')
            target.writestr(item, data)

        target.writestr('word/_rels/fontTable.xml.rels', rels_xml)
        for name, data in font_parts.items():
            target.writestr(name, data)

    shutil.move(tmp_path, docx_path)
    return docx_path
