"""
Shared DOCX helpers extracted from tools/business-plan/generate_plan.py
so the final-submission generators (TIE 251 spec, TIE 204 implementation
details) produce consistent typography.
"""

import re
from datetime import date
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# Palette — matches the business plan figures
NAVY = RGBColor(0x1F, 0x47, 0x88)
DARK = RGBColor(0x2C, 0x3E, 0x50)
GREY = RGBColor(0x88, 0x88, 0x88)
GOLD = RGBColor(0xCC, 0xA8, 0x3D)


def set_cell_background(cell, color_hex):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color_hex)
    tc_pr.append(shd)


def add_page_number_footer(doc, doc_title):
    section = doc.sections[0]
    footer = section.footer
    para = footer.paragraphs[0]
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.add_run(f"EdGame · {doc_title} · {date.today().strftime('%B %Y')}  ·  Page ")
    run = para.add_run()
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), r'PAGE \* MERGEFORMAT')
    run._r.append(fld)


def render_inline(text):
    out, pos = [], 0
    for m in re.finditer(r"\[(\d+)\]", text):
        if m.start() > pos:
            out.append((text[pos:m.start()], False))
        out.append((m.group(0), True))
        pos = m.end()
    if pos < len(text):
        out.append((text[pos:], False))
    return out if out else [(text, False)]


def H1(doc, text):
    p = doc.add_heading(text, level=1)
    for run in p.runs:
        run.font.color.rgb = NAVY
        run.font.size = Pt(22)
        run.font.bold = True


def H2(doc, text):
    p = doc.add_heading(text, level=2)
    for run in p.runs:
        run.font.color.rgb = NAVY
        run.font.size = Pt(15)
        run.font.bold = True


def H3(doc, text):
    p = doc.add_heading(text, level=3)
    for run in p.runs:
        run.font.color.rgb = DARK
        run.font.size = Pt(12)
        run.font.bold = True


def P(doc, text, bold=False, italic=False, color=None, size=11, align=None, space_after=8):
    p = doc.add_paragraph()
    if align == "center":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "right":
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    elif align == "justify":
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(space_after)
    for run_text, sup in render_inline(text):
        r = p.add_run(run_text)
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        if color:
            r.font.color.rgb = color
        if sup:
            r.font.superscript = True
            r.font.size = Pt(size - 2)
    return p


def BULLET(doc, text, size=11):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.space_after = Pt(2)
    for run_text, sup in render_inline(text):
        r = p.add_run(run_text)
        r.font.size = Pt(size)
        if sup:
            r.font.superscript = True
            r.font.size = Pt(size - 2)


def CODE(doc, text, size=9):
    """Render a fixed-width block (e.g. for SurrealQL or pseudocode)."""
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.right_indent = Inches(0.25)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run(text)
    r.font.name = "Menlo"
    r.font.size = Pt(size)
    r.font.color.rgb = DARK


def FIGURE(doc, path, caption, width_inches=6.5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path), width=Inches(width_inches))
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(12)
    r = p2.add_run(caption)
    r.font.size = Pt(9)
    r.font.italic = True
    r.font.color.rgb = GREY


def TABLE(doc, headers, rows, col_widths=None, header_fill="1F4788"):
    t = doc.add_table(rows=1 + len(rows), cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Light Grid Accent 1"
    for j, h in enumerate(headers):
        cell = t.rows[0].cells[j]
        set_cell_background(cell, header_fill)
        cell.text = ""
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.font.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = t.rows[i + 1].cells[j]
            cell.text = ""
            p = cell.paragraphs[0]
            r = p.add_run(str(val))
            r.font.size = Pt(10)
    if col_widths:
        for j, w in enumerate(col_widths):
            for row in t.rows:
                row.cells[j].width = Inches(w)
    doc.add_paragraph()
    return t


def PAGE_BREAK(doc):
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def write_cover(doc, title, subtitle, course, version="Final · v1.0"):
    """Standard cover page."""
    for _ in range(4):
        doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("EdGame")
    r.font.size = Pt(56)
    r.font.bold = True
    r.font.color.rgb = NAVY

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(title)
    r.font.size = Pt(22)
    r.font.color.rgb = DARK
    r.font.bold = True

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(subtitle)
    r.font.size = Pt(14)
    r.font.color.rgb = GREY
    r.font.italic = True

    for _ in range(8):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(course)
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = NAVY

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("KAUST · TIE 251 / 204 Capstone")
    r.font.size = Pt(11)
    r.font.color.rgb = DARK

    for _ in range(8):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(f"{version}  ·  {date.today().strftime('%B %Y')}")
    r.font.size = Pt(10)
    r.font.color.rgb = GREY

    PAGE_BREAK(doc)
