"""
Base template class for portfolio-styled DOCX documents.
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

from header import generate_header_image, OUTPUT_DIR, FONTS_DIR
from font_embed import embed_fonts

# Fonts shipped inside the document so it renders correctly for recipients
# who do not have Bricolage Grotesque installed
FONT_FAMILY = "Bricolage Grotesque"

EMBEDDED_FONTS = {
    FONT_FAMILY: {
        "regular": os.path.join(FONTS_DIR, "BricolageGrotesque-Regular.ttf"),
        "bold": os.path.join(FONTS_DIR, "BricolageGrotesque-Bold.ttf"),
    }
}

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")

# Portfolio colors, adapted for white paper
TEXT_STRONG = RGBColor(21, 11, 17)    # ink, near-black with a warm tint
TEXT_BODY = RGBColor(74, 60, 68)      # warm gray body copy
HEADING_COLOR = RGBColor(196, 18, 106)  # deep fuchsia, 5.6:1 on white
TABLE_HEADER = RGBColor(0, 0, 0)      # black, like the portfolio
ACCENT_EMBER = RGBColor(255, 122, 26)


class BaseTemplate:
    """Base class for all document templates."""

    def __init__(self, contact_info=None, first_name="Joaquin", last_name="Puente"):
        """
        Initialize the template.

        Args:
            contact_info: List of contact info strings for header
            first_name: First name for header
            last_name: Last name for header
        """
        self.contact_info = contact_info or [
            "joaquin.puenteg@outlook.com",
            "+502 5882-2503",
            "www.joaquinpuente.dev"
        ]
        self.first_name = first_name
        self.last_name = last_name
        self.doc = Document()
        self.body_indent = Cm(2.5)

    def _set_document_font(self, font_name=FONT_FAMILY):
        """Set the default font for the entire document."""
        style = self.doc.styles['Normal']
        font = style.font
        font.name = font_name
        font.size = Pt(11)

        rPr = style.element.rPr
        if rPr is None:
            rPr = OxmlElement('w:rPr')
            style.element.append(rPr)

        rFonts = rPr.find(qn('w:rFonts'))
        if rFonts is None:
            rFonts = OxmlElement('w:rFonts')
            rPr.append(rFonts)

        rFonts.set(qn('w:ascii'), font_name)
        rFonts.set(qn('w:hAnsi'), font_name)
        rFonts.set(qn('w:eastAsia'), font_name)
        rFonts.set(qn('w:cs'), font_name)

    def _setup_header(self):
        """Set up the document header with the styled image."""
        # Generate header image (saved to output directory)
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        header_path = os.path.join(OUTPUT_DIR, "header_bg.png")
        generate_header_image(
            self.contact_info,
            self.first_name,
            self.last_name,
            output_path=header_path
        )

        # Set up document margins
        for section in self.doc.sections:
            section.top_margin = Cm(0)
            section.bottom_margin = Cm(2)
            section.left_margin = Cm(0)
            section.right_margin = Cm(0)
            section.header_distance = Cm(0)
            section.gutter = Cm(0)

            page_width = section.page_width
            header = section.header

            # Clear and setup header paragraph
            for p in header.paragraphs:
                p.clear()

            header_para = header.paragraphs[0]
            pPr = header_para._p.get_or_add_pPr()

            # Remove Header style
            pStyle = pPr.find(qn('w:pStyle'))
            if pStyle is not None:
                pPr.remove(pStyle)

            # Set negative indentation for full-bleed
            ind = OxmlElement('w:ind')
            ind.set(qn('w:left'), '-180')
            ind.set(qn('w:right'), '0')
            ind.set(qn('w:firstLine'), '0')
            pPr.append(ind)

            # Set spacing to 0
            spacing = OxmlElement('w:spacing')
            spacing.set(qn('w:before'), '0')
            spacing.set(qn('w:after'), '0')
            spacing.set(qn('w:line'), '240')
            spacing.set(qn('w:lineRule'), 'auto')
            pPr.append(spacing)

            # Add header image
            run = header_para.add_run()
            picture = run.add_picture(header_path, width=page_width + Inches(0.25))

            # Set image margins to 0
            inline = picture._inline
            inline.set(qn('wp:distT'), '0')
            inline.set(qn('wp:distB'), '0')
            inline.set(qn('wp:distL'), '0')
            inline.set(qn('wp:distR'), '0')

    def _set_paragraph_indent(self, para):
        """Apply body text indentation to a paragraph."""
        para.paragraph_format.left_indent = self.body_indent
        para.paragraph_format.right_indent = self.body_indent

    def add_heading(self, text, level=1, color=HEADING_COLOR):
        """Add a styled heading."""
        para = self.doc.add_paragraph()
        self._set_paragraph_indent(para)

        run = para.add_run(text)
        run.bold = True
        run.font.name = FONT_FAMILY
        run.font.color.rgb = color

        if level == 1:
            run.font.size = Pt(18)
            para.paragraph_format.space_before = Pt(18)
        elif level == 2:
            run.font.size = Pt(14)
            para.paragraph_format.space_before = Pt(14)
        else:
            run.font.size = Pt(12)
            para.paragraph_format.space_before = Pt(12)

        return para

    def add_paragraph(self, text, bold=False, color=None):
        """Add a body paragraph."""
        para = self.doc.add_paragraph()
        self._set_paragraph_indent(para)

        run = para.add_run(text)
        run.font.name = FONT_FAMILY
        run.font.size = Pt(11)
        run.bold = bold

        if color:
            run.font.color.rgb = color
        else:
            run.font.color.rgb = TEXT_BODY

        return para

    def add_paragraphs(self, content, bold=False, color=None):
        """
        Add one or more body paragraphs.

        Args:
            content: A string (blank lines split it into separate paragraphs)
                     or a list of strings (one paragraph each)
        """
        if isinstance(content, str):
            blocks = [b.strip() for b in content.split("\n\n")]
        else:
            blocks = [str(b).strip() for b in content]

        return [self.add_paragraph(b, bold=bold, color=color) for b in blocks if b]

    def add_bullet_list(self, items):
        """Add a bulleted list."""
        for item in items:
            para = self.doc.add_paragraph(style='List Bullet')
            self._set_paragraph_indent(para)
            run = para.add_run(item)
            run.font.name = FONT_FAMILY
            run.font.size = Pt(11)
            run.font.color.rgb = TEXT_BODY

    def _set_table_indent(self, table):
        """Indent a table so it lines up with body text."""
        tbl = table._tbl
        tblPr = tbl.tblPr if tbl.tblPr is not None else OxmlElement('w:tblPr')
        if tbl.tblPr is None:
            tbl.insert(0, tblPr)

        # Add table indent (in twips, 1440 twips = 1 inch, ~567 twips = 1 cm)
        tblInd = OxmlElement('w:tblInd')
        tblInd.set(qn('w:w'), '1418')  # ~2.5cm in twips
        tblInd.set(qn('w:type'), 'dxa')
        tblPr.append(tblInd)

    def _borders_element(self, tag, edges, color="FFFFFF"):
        """Build a w:tblBorders / w:tcBorders element painted in one color."""
        borders = OxmlElement(tag)
        for edge in edges:
            element = OxmlElement(f'w:{edge}')
            element.set(qn('w:val'), 'single')
            element.set(qn('w:sz'), '4')
            element.set(qn('w:space'), '0')
            element.set(qn('w:color'), color)
            borders.append(element)
        return borders

    def _remove_table_borders(self, table):
        """
        Paint a table's borders white so it reads as borderless.

        White rather than 'nil' on purpose: Word and LibreOffice draw their own
        light-gray helper gridlines wherever a cell has no border at all, so an
        explicit white border is what actually looks clean on screen.
        """
        tbl = table._tbl
        tblPr = tbl.tblPr if tbl.tblPr is not None else OxmlElement('w:tblPr')
        if tbl.tblPr is None:
            tbl.insert(0, tblPr)

        for existing in tblPr.findall(qn('w:tblBorders')):
            tblPr.remove(existing)
        tblPr.append(self._borders_element(
            'w:tblBorders',
            ('top', 'left', 'bottom', 'right', 'insideH', 'insideV')
        ))

        for row in table.rows:
            for cell in row.cells:
                tcPr = cell._tc.get_or_add_tcPr()
                for existing in tcPr.findall(qn('w:tcBorders')):
                    tcPr.remove(existing)
                tcPr.append(self._borders_element(
                    'w:tcBorders',
                    ('top', 'left', 'bottom', 'right')
                ))

    def add_table(self, headers, rows, header_color=TABLE_HEADER):
        """
        Add a styled table.

        Args:
            headers: List of header strings
            rows: List of row data (each row is a list)
            header_color: RGB color for header row
        """
        # Create table
        table = self.doc.add_table(rows=1, cols=len(headers))
        table.style = 'Table Grid'
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        self._set_table_indent(table)

        # Set header row
        header_row = table.rows[0]
        for i, header_text in enumerate(headers):
            cell = header_row.cells[i]
            cell.text = header_text

            # Style header cell
            para = cell.paragraphs[0]
            run = para.runs[0] if para.runs else para.add_run(header_text)
            run.bold = True
            run.font.name = FONT_FAMILY
            run.font.size = Pt(10)
            run.font.color.rgb = RGBColor(255, 255, 255)

            # Set background color
            shading = OxmlElement('w:shd')
            # Extract RGB hex string from RGBColor
            color_hex = str(header_color)  # Returns hex like '1E7396'
            shading.set(qn('w:fill'), color_hex)
            cell._tc.get_or_add_tcPr().append(shading)

        # Add data rows
        for row_data in rows:
            row = table.add_row()
            for i, cell_text in enumerate(row_data):
                cell = row.cells[i]
                cell.text = str(cell_text)

                para = cell.paragraphs[0]
                if para.runs:
                    run = para.runs[0]
                    run.font.name = FONT_FAMILY
                    run.font.size = Pt(10)
                    run.font.color.rgb = TEXT_STRONG

        return table

    def add_image_caption_table(self, entries):
        """
        Add a borderless one-row-per-band table: images on top, caption lines below.

        Args:
            entries: List of dicts with 'image' (path, optional), 'image_width'
                     (docx length, optional) and 'lines' (list of caption strings)
        """
        if not entries:
            return None

        table = self.doc.add_table(rows=2, cols=len(entries))
        table.style = 'Normal Table'
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        self._set_table_indent(table)
        self._remove_table_borders(table)

        for i, entry in enumerate(entries):
            # Image cell
            image_cell = table.rows[0].cells[i]
            image_cell.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
            image_para = image_cell.paragraphs[0]
            image_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            image_path = entry.get('image')
            if image_path and os.path.exists(image_path):
                image_para.add_run().add_picture(
                    image_path,
                    width=entry.get('image_width', Cm(3.5))
                )

            # Caption cell
            caption_cell = table.rows[1].cells[i]
            caption_cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            for j, line in enumerate(entry.get('lines', [])):
                para = caption_cell.paragraphs[0] if j == 0 else caption_cell.add_paragraph()
                para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                para.paragraph_format.space_before = Pt(0)
                para.paragraph_format.space_after = Pt(0)
                run = para.add_run(line)
                run.font.name = FONT_FAMILY
                run.font.size = Pt(11)
                run.font.color.rgb = TEXT_BODY

        return table

    def add_spacer(self):
        """Add vertical spacing."""
        para = self.doc.add_paragraph()
        self._set_paragraph_indent(para)
        return para

    def build(self):
        """Build the document. Override in subclasses to add content."""
        self._set_document_font(FONT_FAMILY)
        self._setup_header()

    def save(self, output_path):
        """Save the document to a file, with the brand fonts embedded."""
        self.doc.save(output_path)
        embed_fonts(output_path, EMBEDDED_FONTS)
        print(f"Document saved to: {output_path}")
