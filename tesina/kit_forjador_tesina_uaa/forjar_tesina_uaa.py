#!/usr/bin/env python3
"""Motor nativo OOXML para forjar tesinas UAA conformes al manual DO-SEE-IT-05 y APA 7."""

from __future__ import annotations

import copy
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image


FONT_FAMILY = "Times New Roman"
BODY_PT = 12
H1_PT = 14
H2_PT = 13
H3_PT = 12
CAPTION_PT = 11
SOURCE_PT = 10
FOOTNOTE_PT = 10
TABLE_PT = 10.5

PAGE_WIDTH_CM = 21.59
PAGE_HEIGHT_CM = 27.94
MARGIN_LEFT_CM = 3.5
MARGIN_TOP_CM = 3.0
MARGIN_RIGHT_CM = 2.5
MARGIN_BOTTOM_CM = 2.5
CONTENT_WIDTH_CM = PAGE_WIDTH_CM - MARGIN_LEFT_CM - MARGIN_RIGHT_CM  # 15.59 cm
CONTENT_WIDTH_DXA = int(round(CONTENT_WIDTH_CM / 2.54 * 1440))       # 8839 dxa
HANGING_APA_CM = 1.27

ACCENT_HEX = "1B365D"
ACCENT_RGB = RGBColor(0x1B, 0x36, 0x5D)
BLACK_RGB = RGBColor(0x00, 0x00, 0x00)
MUTED_RGB = RGBColor(0x33, 0x33, 0x33)


@dataclass
class TocEntry:
    """Entrada rastreada para indices dinamicos y verificacion de paginacion."""

    kind: str  # 'heading', 'table', 'figure'
    level: int
    label: str
    bookmark: str
    page: str = "1"


@dataclass
class BuildContext:
    """Estado acumulado durante el ensamblado de una pasada OOXML."""

    toc_entries: list[TocEntry] = field(default_factory=list)
    table_counter: int = 0
    figure_counter: int = 0
    listing_counter: int = 0
    bookmark_seq: int = 1
    footnote_seq: int = 0
    footnotes: list[tuple[int, str]] = field(default_factory=list)
    in_body_citations: list[str] = field(default_factory=list)

    def next_bookmark(self, prefix: str) -> str:
        bm = f"_{prefix}{self.bookmark_seq:04d}"
        self.bookmark_seq += 1
        return bm


def set_run_font(
    run,
    size_pt: float = BODY_PT,
    bold: bool = False,
    italic: bool = False,
    color: RGBColor = BLACK_RGB,
) -> None:
    """Aplica tipografia formal unica Times New Roman en las cuatro ranuras OOXML."""
    run.font.name = FONT_FAMILY
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    rpr = run._r.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for slot in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(slot), FONT_FAMILY)


def set_style_font(style, size_pt: float, bold: bool = False, italic: bool = False) -> None:
    """Configura un estilo de documento con tipografia Times New Roman."""
    style.font.name = FONT_FAMILY
    style.font.size = Pt(size_pt)
    style.font.bold = bold
    style.font.italic = italic
    style.font.color.rgb = BLACK_RGB
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for slot in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(slot), FONT_FAMILY)


def apply_uaa_margins(section) -> None:
    """Aplica dimensiones carta y margenes institucionales DO-SEE-IT-05."""
    section.page_width = Cm(PAGE_WIDTH_CM)
    section.page_height = Cm(PAGE_HEIGHT_CM)
    section.left_margin = Cm(MARGIN_LEFT_CM)
    section.top_margin = Cm(MARGIN_TOP_CM)
    section.right_margin = Cm(MARGIN_RIGHT_CM)
    section.bottom_margin = Cm(MARGIN_BOTTOM_CM)
    section.header_distance = Cm(1.25)
    section.footer_distance = Cm(1.25)
    section.gutter = Cm(0)


def configure_styles(doc: Document) -> None:
    """Configura estilos Normal y encabezados conformes a UAA."""
    normal = doc.styles["Normal"]
    set_style_font(normal, BODY_PT, bold=False)
    npf = normal.paragraph_format
    npf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    npf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    npf.line_spacing = 1.5
    npf.space_before = Pt(0)
    npf.space_after = Pt(6)

    for style_name, size_pt, before, after, align in (
        ("Heading 1", H1_PT, 16, 8, WD_ALIGN_PARAGRAPH.LEFT),
        ("Heading 2", H2_PT, 13, 6, WD_ALIGN_PARAGRAPH.LEFT),
        ("Heading 3", H3_PT, 10, 4, WD_ALIGN_PARAGRAPH.LEFT),
    ):
        st = doc.styles[style_name]
        set_style_font(st, size_pt, bold=True)
        pf = st.paragraph_format
        pf.alignment = align
        pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
        pf.line_spacing = 1.15
        pf.space_before = Pt(before)
        pf.space_after = Pt(after)
        pf.keep_with_next = True


def add_bookmark(paragraph, name: str, bm_id: int) -> None:
    """Envuelve el contenido actual del parrafo con un marcador OOXML navegable."""
    start = OxmlElement("w:bookmarkStart")
    start.set(qn("w:id"), str(bm_id))
    start.set(qn("w:name"), name)
    end = OxmlElement("w:bookmarkEnd")
    end.set(qn("w:id"), str(bm_id))
    p_el = paragraph._p
    ppr = p_el.find(qn("w:pPr"))
    insert_idx = 1 if ppr is not None else 0
    p_el.insert(insert_idx, start)
    p_el.append(end)


def append_footnote_ref(paragraph, ctx: BuildContext, note_text: str) -> None:
    """Agrega una referencia de nota al pie nativa en el parrafo."""
    ctx.footnote_seq += 1
    fid = ctx.footnote_seq
    ctx.footnotes.append((fid, note_text))
    run = paragraph.add_run()
    set_run_font(run, size_pt=BODY_PT)
    rpr = run._r.get_or_add_rPr()
    vert = OxmlElement("w:vertAlign")
    vert.set(qn("w:val"), "superscript")
    rpr.append(vert)
    ref = OxmlElement("w:footnoteReference")
    ref.set(qn("w:id"), str(fid))
    run._r.append(ref)


INLINE_TOKEN_RE = re.compile(
    r"(\[\[fn:[^\]]+\]\]|_\{[^}]+\}|\*\*[^*]+\*\*|\*[^*\n]+\*|`[^`\n]+`)"
)


def add_formatted_runs(
    paragraph,
    text: str,
    *,
    size_pt: float = BODY_PT,
    base_bold: bool = False,
    base_italic: bool = False,
    color: RGBColor = BLACK_RGB,
    ctx: BuildContext | None = None,
) -> None:
    """Convierte marcado ligero inline (*cursiva*, **negrita**, `codigo`, _{sub}, [[fn:...]]) a runs limpios."""
    pos = 0
    for match in INLINE_TOKEN_RE.finditer(text):
        if match.start() > pos:
            plain = text[pos : match.start()]
            r = paragraph.add_run(plain)
            set_run_font(r, size_pt=size_pt, bold=base_bold, italic=base_italic, color=color)

        token = match.group(0)
        if token.startswith("[[fn:") and token.endswith("]]"):
            if ctx is not None:
                append_footnote_ref(paragraph, ctx, token[5:-2].strip())
        elif token.startswith("_{") and token.endswith("}"):
            r = paragraph.add_run(token[2:-1])
            set_run_font(r, size_pt=size_pt, bold=base_bold, italic=base_italic, color=color)
            rpr = r._r.get_or_add_rPr()
            va = OxmlElement("w:vertAlign")
            va.set(qn("w:val"), "subscript")
            rpr.append(va)
        elif token.startswith("**") and token.endswith("**"):
            r = paragraph.add_run(token[2:-2])
            set_run_font(r, size_pt=size_pt, bold=True, italic=base_italic, color=color)
        elif token.startswith("*") and token.endswith("*"):
            r = paragraph.add_run(token[1:-1])
            set_run_font(r, size_pt=size_pt, bold=base_bold, italic=True, color=color)
        elif token.startswith("`") and token.endswith("`"):
            r = paragraph.add_run(token[1:-1])
            set_run_font(
                r,
                size_pt=size_pt,
                bold=base_bold,
                italic=False,
                color=RGBColor(0x1F, 0x29, 0x37),
            )
        pos = match.end()

    if pos < len(text):
        r = paragraph.add_run(text[pos:])
        set_run_font(r, size_pt=size_pt, bold=base_bold, italic=base_italic, color=color)


def add_body_paragraph(
    doc: Document,
    text: str,
    ctx: BuildContext,
    *,
    align: WD_ALIGN_PARAGRAPH = WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_after: float = 6,
    italic: bool = False,
) -> Any:
    """Inserta un parrafo de cuerpo con interlineado 1.5 y tipografia uniforme."""
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = 1.5
    pf.space_before = Pt(0)
    pf.space_after = Pt(space_after)
    add_formatted_runs(p, text, size_pt=BODY_PT, base_italic=italic, ctx=ctx)
    return p


def add_bullet_item(doc: Document, text: str, ctx: BuildContext, *, ordered_prefix: str | None = None) -> Any:
    """Inserta un elemento de lista con sangria limpia en Times New Roman 12 pt."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.left_indent = Cm(0.95)
    pf.first_line_indent = Cm(-0.45)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = 1.5
    pf.space_before = Pt(0)
    pf.space_after = Pt(4)
    marker = f"{ordered_prefix} " if ordered_prefix else "•  "
    mr = p.add_run(marker)
    set_run_font(mr, size_pt=BODY_PT, bold=bool(ordered_prefix))
    add_formatted_runs(p, text, size_pt=BODY_PT, ctx=ctx)
    return p


def add_equation_block(doc: Document, formula: str, number: str) -> None:
    """Muestra una formula centrada con numeracion a la derecha."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_before = Pt(6)
    pf.space_after = Pt(8)
    ppr = p._p.get_or_add_pPr()
    tabs = OxmlElement("w:tabs")
    t_center = OxmlElement("w:tab")
    t_center.set(qn("w:val"), "center")
    t_center.set(qn("w:pos"), str(CONTENT_WIDTH_DXA // 2))
    t_right = OxmlElement("w:tab")
    t_right.set(qn("w:val"), "right")
    t_right.set(qn("w:pos"), str(CONTENT_WIDTH_DXA))
    tabs.append(t_center)
    tabs.append(t_right)
    ppr.append(tabs)
    r0 = p.add_run("\t")
    set_run_font(r0, size_pt=BODY_PT)
    add_formatted_runs(p, formula, size_pt=BODY_PT, base_italic=True)
    r1 = p.add_run("\t")
    set_run_font(r1, size_pt=BODY_PT)
    rn = p.add_run(f"({number})")
    set_run_font(rn, size_pt=BODY_PT)


def add_heading_tracked(
    doc: Document,
    text: str,
    level: int,
    ctx: BuildContext,
    *,
    track_in_toc: bool = True,
    page_break_before: bool = False,
) -> Any:
    """Agrega un encabezado nativo Word (Heading 1..3) con marcador rastreable para el indice."""
    style_name = {1: "Heading 1", 2: "Heading 2", 3: "Heading 3"}[level]
    size_map = {1: H1_PT, 2: H2_PT, 3: H3_PT}
    p = doc.add_paragraph(style=style_name)
    if page_break_before:
        p.paragraph_format.page_break_before = True
    r = p.add_run(text)
    set_run_font(r, size_pt=size_map[level], bold=True, color=BLACK_RGB)
    bm = ctx.next_bookmark("Toc")
    add_bookmark(p, bm, ctx.bookmark_seq + 1000)
    if track_in_toc:
        ctx.toc_entries.append(TocEntry(kind="heading", level=level, label=text, bookmark=bm))
    return p


def add_unnumbered_section_title(
    doc: Document,
    text: str,
    *,
    align=WD_ALIGN_PARAGRAPH.CENTER,
    page_break_before: bool = False,
) -> Any:
    """Encabezado formal de secciones preliminares que no entran en Heading 1 ni en TOC."""
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_before = Pt(4)
    pf.space_after = Pt(12)
    pf.keep_with_next = True
    if page_break_before:
        pf.page_break_before = True
    r = p.add_run(text)
    set_run_font(r, size_pt=H1_PT, bold=True)
    return p


def set_cell_shading(cell, fill_hex: str) -> None:
    tcpr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcpr.append(shd)


def set_cell_margins(cell, top: int = 75, bottom: int = 75, left: int = 110, right: int = 110) -> None:
    tcpr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tc_mar.append(node)
    tcpr.append(tc_mar)


def set_cell_borders(cell, *, top: str | None = None, bottom: str | None = None, sz_top: str = "12", sz_bot: str = "8") -> None:
    tcpr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = OxmlElement(f"w:{side}")
        if side == "top" and top:
            b.set(qn("w:val"), "single")
            b.set(qn("w:sz"), sz_top)
            b.set(qn("w:color"), top)
        elif side == "bottom" and bottom:
            b.set(qn("w:val"), "single")
            b.set(qn("w:sz"), sz_bot)
            b.set(qn("w:color"), bottom)
        else:
            b.set(qn("w:val"), "none")
        borders.append(b)
    tcpr.append(borders)


def add_table_block(
    doc: Document,
    title: str,
    headers: list[str],
    rows: list[list[str]],
    source: str,
    ctx: BuildContext,
    col_widths_cm: list[float] | None = None,
) -> None:
    """Inserta una tabla academica estilo APA/UAA con numeracion secuencial, cabecera repetida y fuente."""
    ctx.table_counter += 1
    t_num = ctx.table_counter
    bm = ctx.next_bookmark("Tbl")

    cap_label = f"Tabla {t_num}. {title}"
    p_num = doc.add_paragraph()
    p_num.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p_num.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_before = Pt(10)
    pf.space_after = Pt(4)
    pf.keep_with_next = True
    r_num = p_num.add_run(f"Tabla {t_num}. ")
    set_run_font(r_num, size_pt=CAPTION_PT, bold=True)
    r_title = p_num.add_run(title)
    set_run_font(r_title, size_pt=CAPTION_PT, italic=True)
    add_bookmark(p_num, bm, ctx.bookmark_seq + 3000)
    ctx.toc_entries.append(TocEntry(kind="table", level=1, label=cap_label, bookmark=bm))

    num_cols = len(headers)
    if col_widths_cm is None:
        widths = [CONTENT_WIDTH_CM / num_cols] * num_cols
    else:
        scale = CONTENT_WIDTH_CM / sum(col_widths_cm)
        widths = [w * scale for w in col_widths_cm]

    table = doc.add_table(rows=1 + len(rows), cols=num_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    col_dxa = [int(round(w / 2.54 * 1440)) for w in widths]
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(sum(col_dxa)))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_layout = OxmlElement("w:tblLayout")
    tbl_layout.set(qn("w:type"), "fixed")
    tbl_pr.append(tbl_layout)

    tbl_grid = table._tbl.tblGrid
    if tbl_grid is not None:
        for gc, dxa in zip(tbl_grid.findall(qn("w:gridCol")), col_dxa):
            gc.set(qn("w:w"), str(dxa))

    tbl_borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/>'
        '<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/>'
        "</w:tblBorders>"
    )
    tbl_pr.append(tbl_borders)

    # Fila de encabezado
    hdr_row = table.rows[0]
    tr_pr = hdr_row._tr.get_or_add_trPr()
    tr_pr.append(OxmlElement("w:tblHeader"))
    tr_pr.append(OxmlElement("w:cantSplit"))

    for c_idx, hdr_text in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        cell.width = Cm(widths[c_idx])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(cell, "EDF2F7")
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        set_cell_borders(cell, top=ACCENT_HEX, bottom=ACCENT_HEX, sz_top="12", sz_bot="8")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        cpf = p.paragraph_format
        cpf.line_spacing_rule = WD_LINE_SPACING.SINGLE
        cpf.space_before = Pt(0)
        cpf.space_after = Pt(0)
        add_formatted_runs(p, hdr_text, size_pt=TABLE_PT, base_bold=True, ctx=ctx)

    # Filas de datos
    for r_idx, row_vals in enumerate(rows):
        row = table.rows[r_idx + 1]
        r_tr_pr = row._tr.get_or_add_trPr()
        r_tr_pr.append(OxmlElement("w:cantSplit"))
        is_last = r_idx == len(rows) - 1
        for c_idx, val in enumerate(row_vals):
            cell = row.cells[c_idx]
            cell.width = Cm(widths[c_idx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            if r_idx % 2 == 1:
                set_cell_shading(cell, "FAFBFD")
            set_cell_margins(cell, top=65, bottom=65, left=100, right=100)
            if is_last:
                set_cell_borders(cell, bottom=ACCENT_HEX, sz_bot="12")
            else:
                set_cell_borders(cell, bottom="D9E2EC", sz_bot="4")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            cpf = p.paragraph_format
            cpf.line_spacing_rule = WD_LINE_SPACING.SINGLE
            cpf.space_before = Pt(0)
            cpf.space_after = Pt(0)
            add_formatted_runs(p, val, size_pt=TABLE_PT, ctx=ctx)

    p_src = doc.add_paragraph()
    p_src.alignment = WD_ALIGN_PARAGRAPH.LEFT
    spf = p_src.paragraph_format
    spf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    spf.space_before = Pt(3)
    spf.space_after = Pt(10)
    r_lbl = p_src.add_run("Fuente: ")
    set_run_font(r_lbl, size_pt=SOURCE_PT, italic=True, color=MUTED_RGB)
    r_val = p_src.add_run(source)
    set_run_font(r_val, size_pt=SOURCE_PT, color=MUTED_RGB)


def add_figure_block(
    doc: Document,
    image_path: str | Path,
    caption: str,
    source: str,
    ctx: BuildContext,
    *,
    width_cm: float = 14.5,
) -> None:
    """Inserta una imagen optimizada centrada con pie numerado y nota de fuente abajo."""
    ctx.figure_counter += 1
    f_num = ctx.figure_counter
    bm = ctx.next_bookmark("Fig")

    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    ipf = p_img.paragraph_format
    ipf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    ipf.space_before = Pt(8)
    ipf.space_after = Pt(4)
    ipf.keep_with_next = True
    run_img = p_img.add_run()
    run_img.add_picture(str(image_path), width=Cm(min(width_cm, CONTENT_WIDTH_CM)))

    full_label = f"Figura {f_num}. {caption}"
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cpf = p_cap.paragraph_format
    cpf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    cpf.space_before = Pt(0)
    cpf.space_after = Pt(2)
    cpf.keep_with_next = True
    r_fn = p_cap.add_run(f"Figura {f_num}. ")
    set_run_font(r_fn, size_pt=CAPTION_PT, bold=True)
    add_formatted_runs(p_cap, caption, size_pt=CAPTION_PT, base_italic=True, ctx=ctx)
    add_bookmark(p_cap, bm, ctx.bookmark_seq + 5000)
    ctx.toc_entries.append(TocEntry(kind="figure", level=1, label=full_label, bookmark=bm))

    p_src = doc.add_paragraph()
    p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
    spf = p_src.paragraph_format
    spf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    spf.space_before = Pt(0)
    spf.space_after = Pt(10)
    r_lbl = p_src.add_run("Fuente: ")
    set_run_font(r_lbl, size_pt=SOURCE_PT, italic=True, color=MUTED_RGB)
    r_val = p_src.add_run(source)
    set_run_font(r_val, size_pt=SOURCE_PT, color=MUTED_RGB)


def add_code_listing_block(doc: Document, title: str, code: str, source: str, ctx: BuildContext) -> None:
    """Inserta un listado tecnico acotado con tipografia unica Times New Roman a -2 pt e interlineado sencillo."""
    ctx.listing_counter += 1
    l_num = ctx.listing_counter

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    tpf = p_title.paragraph_format
    tpf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    tpf.space_before = Pt(8)
    tpf.space_after = Pt(3)
    tpf.keep_with_next = True
    r1 = p_title.add_run(f"Listado técnico {l_num}. ")
    set_run_font(r1, size_pt=CAPTION_PT, bold=True)
    r2 = p_title.add_run(title)
    set_run_font(r2, size_pt=CAPTION_PT, italic=True)

    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.rows[0].cells[0]
    cell.width = Cm(CONTENT_WIDTH_CM)
    tr_pr = table.rows[0]._tr.get_or_add_trPr()
    tr_pr.append(OxmlElement("w:cantSplit"))
    set_cell_shading(cell, "F7F9FC")
    set_cell_margins(cell, top=90, bottom=90, left=140, right=120)

    tcpr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:color="CBD5E1"/>'
        f'<w:left w:val="single" w:sz="18" w:color="{ACCENT_HEX}"/>'
        f'<w:bottom w:val="single" w:sz="4" w:color="CBD5E1"/>'
        f'<w:right w:val="single" w:sz="4" w:color="CBD5E1"/>'
        "</w:tcBorders>"
    )
    tcpr.append(borders)

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    r = p.add_run(code.strip())
    set_run_font(r, size_pt=FOOTNOTE_PT, color=RGBColor(0x1E, 0x29, 0x3B))

    p_src = doc.add_paragraph()
    p_src.alignment = WD_ALIGN_PARAGRAPH.LEFT
    spf = p_src.paragraph_format
    spf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    spf.space_before = Pt(3)
    spf.space_after = Pt(8)
    r_lbl = p_src.add_run("Fuente: ")
    set_run_font(r_lbl, size_pt=SOURCE_PT, italic=True, color=MUTED_RGB)
    r_val = p_src.add_run(source)
    set_run_font(r_val, size_pt=SOURCE_PT, color=MUTED_RGB)


def add_apa_reference(doc: Document, ref_text: str) -> None:
    """Agrega una referencia APA 7 con sangria francesa exacta de 1.27 cm (720 dxa)."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.left_indent = Cm(HANGING_APA_CM)
    pf.first_line_indent = Cm(-HANGING_APA_CM)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = 1.5
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)
    add_formatted_runs(p, ref_text, size_pt=BODY_PT)


def clear_footer(section) -> None:
    """Desvincula y limpia el pie de pagina para secciones sin numeracion."""
    footer = section.footer
    footer.is_linked_to_previous = False
    for p in list(footer.paragraphs):
        p._element.getparent().remove(p._element)
    p = footer.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)


def setup_arabic_footer(section, *, start_at: int | None = None, link_previous: bool = False) -> None:
    """Configura numeracion arabiga continua en esquina inferior derecha."""
    footer = section.footer
    footer.is_linked_to_previous = link_previous
    if not link_previous:
        for p in list(footer.paragraphs):
            p._element.getparent().remove(p._element)
        p = footer.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        pf = p.paragraph_format
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        add_field_run(p, "PAGE", size_pt=11)

    if start_at is not None:
        sect_pr = section._sectPr
        pg_num = sect_pr.find(qn("w:pgNumType"))
        if pg_num is None:
            pg_num = OxmlElement("w:pgNumType")
            sect_pr.append(pg_num)
        pg_num.set(qn("w:fmt"), "decimal")
        pg_num.set(qn("w:start"), str(start_at))
    else:
        sect_pr = section._sectPr
        pg_num = sect_pr.find(qn("w:pgNumType"))
        if pg_num is not None:
            sect_pr.remove(pg_num)


def add_field_run(paragraph, instr: str, *, size_pt: float = BODY_PT) -> None:
    """Agrega un campo simple XML (p. ej. PAGE)."""
    r1 = paragraph.add_run()
    set_run_font(r1, size_pt=size_pt)
    fc1 = OxmlElement("w:fldChar")
    fc1.set(qn("w:fldCharType"), "begin")
    r1._r.append(fc1)

    r2 = paragraph.add_run()
    set_run_font(r2, size_pt=size_pt)
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = f" {instr} "
    r2._r.append(it)

    r3 = paragraph.add_run()
    set_run_font(r3, size_pt=size_pt)
    fc2 = OxmlElement("w:fldChar")
    fc2.set(qn("w:fldCharType"), "separate")
    r3._r.append(fc2)

    r4 = paragraph.add_run("1")
    set_run_font(r4, size_pt=size_pt)

    r5 = paragraph.add_run()
    set_run_font(r5, size_pt=size_pt)
    fc3 = OxmlElement("w:fldChar")
    fc3.set(qn("w:fldCharType"), "end")
    r5._r.append(fc3)


def enable_update_fields_on_open(doc: Document) -> None:
    """Activa w:updateFields en word/settings.xml para actualizacion automatica de TOC al abrir en Word."""
    settings = doc.settings.element
    existing = settings.find(qn("w:updateFields"))
    if existing is None:
        uf = OxmlElement("w:updateFields")
        uf.set(qn("w:val"), "true")
        settings.append(uf)


def write_footnotes_part(doc: Document, footnotes: list[tuple[int, str]]) -> None:
    """Genera word/footnotes.xml nativo con tipografia Times New Roman a 10 pt e interlineado 1.0."""
    if not footnotes:
        return
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    from docx.opc.packuri import PackURI
    from docx.opc.part import Part

    fn_root = OxmlElement("w:footnotes")

    # Separadores obligatorios -1 y 0
    for special_id, fn_type, tag in (
        ("-1", "separator", "w:separator"),
        ("0", "continuationSeparator", "w:continuationSeparator"),
    ):
        fn_el = OxmlElement("w:footnote")
        fn_el.set(qn("w:type"), fn_type)
        fn_el.set(qn("w:id"), special_id)
        p = OxmlElement("w:p")
        r = OxmlElement("w:r")
        r.append(OxmlElement(tag))
        p.append(r)
        fn_el.append(p)
        fn_root.append(fn_el)

    for fid, note_text in footnotes:
        fn_el = OxmlElement("w:footnote")
        fn_el.set(qn("w:id"), str(fid))
        p = OxmlElement("w:p")
        ppr = OxmlElement("w:pPr")
        spacing = OxmlElement("w:spacing")
        spacing.set(qn("w:line"), "240")
        spacing.set(qn("w:lineRule"), "auto")
        spacing.set(qn("w:before"), "0")
        spacing.set(qn("w:after"), "40")
        ppr.append(spacing)
        p.append(ppr)

        # Superindice del numero
        r_ref = OxmlElement("w:r")
        rpr_ref = OxmlElement("w:rPr")
        rf1 = OxmlElement("w:rFonts")
        for s in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf1.set(qn(s), FONT_FAMILY)
        sz1 = OxmlElement("w:sz")
        sz1.set(qn("w:val"), str(FOOTNOTE_PT * 2))
        va1 = OxmlElement("w:vertAlign")
        va1.set(qn("w:val"), "superscript")
        rpr_ref.extend([rf1, sz1, va1])
        r_ref.append(rpr_ref)
        r_ref.append(OxmlElement("w:footnoteRef"))
        p.append(r_ref)

        r_txt = OxmlElement("w:r")
        rpr_txt = OxmlElement("w:rPr")
        rf2 = OxmlElement("w:rFonts")
        for s in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf2.set(qn(s), FONT_FAMILY)
        sz2 = OxmlElement("w:sz")
        sz2.set(qn("w:val"), str(FOOTNOTE_PT * 2))
        rpr_txt.extend([rf2, sz2])
        r_txt.append(rpr_txt)
        t = OxmlElement("w:t")
        t.set(qn("xml:space"), "preserve")
        t.text = f" {note_text}"
        r_txt.append(t)
        p.append(r_txt)
        fn_el.append(p)
        fn_root.append(fn_el)

    from lxml import etree

    xml_bytes = etree.tostring(fn_root, xml_declaration=True, encoding="UTF-8", standalone=True)
    part = Part(
        PackURI("/word/footnotes.xml"),
        "application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml",
        xml_bytes,
        doc.part.package,
    )
    doc.part.relate_to(part, RT.FOOTNOTES)


def add_toc_block(
    doc: Document,
    title: str,
    instr: str,
    entries: list[TocEntry],
) -> None:
    """Crea un indice con campo nativo Word + entradas hipervinculadas con lider de puntos."""
    add_unnumbered_section_title(doc, title, align=WD_ALIGN_PARAGRAPH.LEFT)

    if not entries:
        p = doc.add_paragraph("No se registraron elementos en esta seccion.")
        p.paragraph_format.line_spacing = 1.5
        set_run_font(p.runs[0], size_pt=BODY_PT, italic=True)
        return

    # Campo inicial del indice
    p_start = doc.add_paragraph()
    p_start.paragraph_format.line_spacing = 1.0
    p_start.paragraph_format.space_before = Pt(0)
    p_start.paragraph_format.space_after = Pt(0)
    r_b = p_start.add_run()
    set_run_font(r_b, size_pt=11)
    fc_b = OxmlElement("w:fldChar")
    fc_b.set(qn("w:fldCharType"), "begin")
    r_b._r.append(fc_b)

    r_i = p_start.add_run()
    set_run_font(r_i, size_pt=11)
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = f" {instr} "
    r_i._r.append(it)

    r_s = p_start.add_run()
    set_run_font(r_s, size_pt=11)
    fc_s = OxmlElement("w:fldChar")
    fc_s.set(qn("w:fldCharType"), "separate")
    r_s._r.append(fc_s)

    for entry in entries:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf = p.paragraph_format
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
        pf.space_before = Pt(1.5 if entry.level > 1 else 3)
        pf.space_after = Pt(1.5 if entry.level > 1 else 3)
        indent_cm = {1: 0.0, 2: 0.55, 3: 1.10}.get(entry.level, 0.0)
        pf.left_indent = Cm(indent_cm)

        ppr = p._p.get_or_add_pPr()
        tabs = OxmlElement("w:tabs")
        tab = OxmlElement("w:tab")
        tab.set(qn("w:val"), "right")
        tab.set(qn("w:leader"), "dot")
        tab.set(qn("w:pos"), str(CONTENT_WIDTH_DXA))
        tabs.append(tab)
        ppr.append(tabs)

        hyperlink = OxmlElement("w:hyperlink")
        hyperlink.set(qn("w:anchor"), entry.bookmark)
        hyperlink.set(qn("w:history"), "1")

        def make_toc_run(txt: str, is_bold: bool) -> OxmlElement:
            r = OxmlElement("w:r")
            rpr = OxmlElement("w:rPr")
            rf = OxmlElement("w:rFonts")
            for slot in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
                rf.set(qn(slot), FONT_FAMILY)
            rpr.append(rf)
            if is_bold:
                rpr.append(OxmlElement("w:b"))
            sz = OxmlElement("w:sz")
            sz.set(qn("w:val"), "22")  # 11 pt
            rpr.append(sz)
            col = OxmlElement("w:color")
            col.set(qn("w:val"), "000000")
            rpr.append(col)
            r.append(rpr)
            t = OxmlElement("w:t")
            t.set(qn("xml:space"), "preserve")
            t.text = txt
            r.append(t)
            return r

        is_top = entry.kind == "heading" and entry.level == 1
        hyperlink.append(make_toc_run(entry.label, is_top))
        r_tab = OxmlElement("w:r")
        r_tab.append(OxmlElement("w:tab"))
        hyperlink.append(r_tab)
        hyperlink.append(make_toc_run(str(entry.page), is_top))
        p._p.append(hyperlink)

    # Cierre del campo TOC
    p_end = doc.add_paragraph()
    p_end.paragraph_format.line_spacing = 1.0
    p_end.paragraph_format.space_before = Pt(0)
    p_end.paragraph_format.space_after = Pt(0)
    r_e = p_end.add_run()
    set_run_font(r_e, size_pt=11)
    fc_e = OxmlElement("w:fldChar")
    fc_e.set(qn("w:fldCharType"), "end")
    r_e._r.append(fc_e)


def _add_cover_rule(doc: Document, color_hex: str = ACCENT_HEX, sz: str = "12", after_pt: float = 10, before_pt: float = 4) -> None:
    """Agrega una linea horizontal ceremonial discreta para estructurar la portada."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_before = Pt(before_pt)
    pf.space_after = Pt(after_pt)
    ppr = p._p.get_or_add_pPr()
    p_bdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:bottom w:val="double" w:sz="{sz}" w:space="1" w:color="{color_hex}"/>'
        "</w:pBdr>"
    )
    ppr.append(p_bdr)


def render_cover(doc: Document, meta: dict[str, Any], logo_path: Path | None) -> None:
    """Construye una portada oficial UAA sobria, institucional y equilibrada sin numeracion visible."""
    # Cintillo superior institucional doble
    _add_cover_rule(doc, color_hex=ACCENT_HEX, sz="8", before_pt=0, after_pt=12)

    if logo_path and logo_path.exists():
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(0)
        p_logo.paragraph_format.space_after = Pt(12)
        p_logo.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p_logo.add_run().add_picture(str(logo_path), width=Cm(6.0))

    for txt, sz, bld, col, after in (
        (meta["universidad"], 15, True, ACCENT_RGB, 3),
        (meta["centro"], 12.5, True, BLACK_RGB, 3),
        (meta["departamento"], 11.5, True, MUTED_RGB, 6),
    ):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf = p.paragraph_format
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
        pf.space_before = Pt(0)
        pf.space_after = Pt(after)
        r = p.add_run(txt)
        set_run_font(r, size_pt=sz, bold=bld, color=col)

    _add_cover_rule(doc, color_hex="B48228", sz="6", before_pt=6, after_pt=16)

    p_type = doc.add_paragraph()
    p_type.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_type.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p_type.paragraph_format.space_before = Pt(2)
    p_type.paragraph_format.space_after = Pt(12)
    r_type = p_type.add_run("T E S I N A")
    set_run_font(r_type, size_pt=15, bold=True, color=ACCENT_RGB)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p_title.paragraph_format.line_spacing = 1.2
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(8)
    r_title = p_title.add_run(meta["titulo"].upper())
    set_run_font(r_title, size_pt=13.5, bold=True, color=BLACK_RGB)

    if meta.get("subtitulo"):
        p_sub = doc.add_paragraph()
        p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_sub.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p_sub.paragraph_format.space_before = Pt(0)
        p_sub.paragraph_format.space_after = Pt(6)
        r_sub = p_sub.add_run(meta["subtitulo"])
        set_run_font(r_sub, size_pt=11, italic=True, color=MUTED_RGB)

    _add_cover_rule(doc, color_hex="B48228", sz="6", before_pt=8, after_pt=20)

    p_pres = doc.add_paragraph()
    p_pres.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_pres.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p_pres.paragraph_format.space_after = Pt(6)
    r_pr = p_pres.add_run("PRESENTAN")
    set_run_font(r_pr, size_pt=11.5, bold=True, color=ACCENT_RGB)

    for author in meta["autores"]:
        pa = doc.add_paragraph()
        pa.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pa.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        pa.paragraph_format.space_after = Pt(3)
        ra = pa.add_run(author)
        set_run_font(ra, size_pt=12, bold=False)

    tail_blocks = [
        ("", 12, False, False, BLACK_RGB, 14),
        (meta["grado"], 11.5, True, False, BLACK_RGB, 4),
        (meta["materia"], 11, False, True, MUTED_RGB, 20),
        ("TUTOR", 11.5, True, False, ACCENT_RGB, 4),
        (meta["tutor"], 12, False, False, BLACK_RGB, 18),
    ]
    for txt, sz, bld, itl, col, after in tail_blocks:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf = p.paragraph_format
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
        pf.space_before = Pt(0)
        pf.space_after = Pt(after)
        if txt:
            r = p.add_run(txt)
            set_run_font(r, size_pt=sz, bold=bld, italic=itl, color=col)

    _add_cover_rule(doc, color_hex=ACCENT_HEX, sz="8", before_pt=4, after_pt=8)
    p_city = doc.add_paragraph()
    p_city.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_city.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p_city.paragraph_format.space_before = Pt(0)
    p_city.paragraph_format.space_after = Pt(0)
    r_city = p_city.add_run(meta["lugar_fecha"])
    set_run_font(r_city, size_pt=12, bold=True, color=ACCENT_RGB)


def render_authorizations_page(doc: Document, meta: dict[str, Any], ctx: BuildContext) -> None:
    """Agrega la hoja formal posterior de autorizaciones / voto aprobatorio de la UAA."""
    add_unnumbered_section_title(
        doc,
        "AUTORIZACIÓN DE IMPRESIÓN Y ENTREGA RECEPCIONAL",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        page_break_before=True,
    )
    for par in meta["autorizacion_parrafos"]:
        add_body_paragraph(doc, par, ctx, space_after=8)

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_after = Pt(28)

    sig_table = doc.add_table(rows=2, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_table.autofit = False
    dept_title = meta.get("departamento_titulo", meta["departamento"].title().replace(" De ", " de "))
    sigs = [
        (f"{meta['tutor']}\nTutor Académico de Tesina", f"Jefatura del {dept_title}\nUniversidad Autónoma de Aguascalientes"),
        ("Revisor / Sinodal de Área\nIngeniería en Sistemas Computacionales", f"Lugar y fecha:\n{meta['lugar_fecha']}"),
    ]
    for r_i, pair in enumerate(sigs):
        for c_i, text in enumerate(pair):
            cell = sig_table.rows[r_i].cells[c_i]
            cell.width = Cm(CONTENT_WIDTH_CM / 2)
            set_cell_margins(cell, top=180, bottom=120, left=120, right=120)
            set_cell_borders(cell, top="333333", sz_top="6")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            p.paragraph_format.space_after = Pt(18 if r_i == 0 else 0)
            r = p.add_run(text)
            set_run_font(r, size_pt=10.5)


def render_acronyms_table(
    doc: Document,
    acronyms: list[tuple[str, str]],
    ctx: BuildContext,
    *,
    page_break_before: bool = False,
) -> None:
    """Genera el apartado preliminar de acronimos y siglas."""
    add_unnumbered_section_title(
        doc,
        "Lista de Acrónimos y Siglas",
        align=WD_ALIGN_PARAGRAPH.LEFT,
        page_break_before=page_break_before,
    )
    add_body_paragraph(
        doc,
        "A continuación se enlistan en orden alfabético las siglas técnicas y metodológicas empleadas a lo largo de la tesina.",
        ctx,
        space_after=8,
    )
    table = doc.add_table(rows=1 + len(acronyms), cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    widths = [3.6, CONTENT_WIDTH_CM - 3.6]
    acr_dxa = [int(round(w / 2.54 * 1440)) for w in widths]
    acr_pr = table._tbl.tblPr
    acr_layout = OxmlElement("w:tblLayout")
    acr_layout.set(qn("w:type"), "fixed")
    acr_pr.append(acr_layout)
    if table._tbl.tblGrid is not None:
        for gc, dxa in zip(table._tbl.tblGrid.findall(qn("w:gridCol")), acr_dxa):
            gc.set(qn("w:w"), str(dxa))

    hdr = table.rows[0]
    hdr._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
    hdr._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    for idx, title in enumerate(("Sigla", "Significado")):
        c = hdr.cells[idx]
        c.width = Cm(widths[idx])
        set_cell_shading(c, "EDF2F7")
        set_cell_margins(c, top=70, bottom=70, left=100, right=100)
        set_cell_borders(c, top=ACCENT_HEX, bottom=ACCENT_HEX, sz_top="12", sz_bot="8")
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(title)
        set_run_font(r, size_pt=TABLE_PT, bold=True)

    for r_idx, (sigla, desc) in enumerate(acronyms):
        row = table.rows[r_idx + 1]
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        is_last = r_idx == len(acronyms) - 1
        for c_idx, val in enumerate((sigla, desc)):
            c = row.cells[c_idx]
            c.width = Cm(widths[c_idx])
            set_cell_margins(c, top=55, bottom=55, left=100, right=100)
            set_cell_borders(c, bottom=ACCENT_HEX if is_last else "D9E2EC", sz_bot="12" if is_last else "4")
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            set_run_font(r, size_pt=TABLE_PT, bold=(c_idx == 0))


def _resolve_asset_path(raw_path: str | Path, base_dir: Path) -> Path:
    """Resuelve rutas relativas de imagenes/logos dentro del kit o el repositorio."""
    p = Path(raw_path)
    if p.is_absolute():
        return p
    for root_cand in (base_dir, Path(__file__).resolve().parent, base_dir.parent, base_dir / "06_entrega_final"):
        cand = root_cand / p
        if cand.exists():
            return cand
    return base_dir / p


def render_blocks(doc: Document, blocks: list[dict[str, Any]], ctx: BuildContext, base_dir: Path) -> None:
    """Despacha de manera uniforme los bloques estructurados de cada capitulo o anexo."""
    for blk in blocks:
        btype = blk["type"]
        if btype == "h1":
            add_heading_tracked(
                doc,
                blk["text"],
                1,
                ctx,
                track_in_toc=blk.get("toc", True),
                page_break_before=blk.get("page_break", False),
            )
        elif btype == "h2":
            add_heading_tracked(
                doc,
                blk["text"],
                2,
                ctx,
                track_in_toc=blk.get("toc", True),
                page_break_before=blk.get("page_break", False),
            )
        elif btype == "h3":
            add_heading_tracked(
                doc,
                blk["text"],
                3,
                ctx,
                track_in_toc=blk.get("toc", True),
                page_break_before=blk.get("page_break", False),
            )
        elif btype == "p":
            add_body_paragraph(
                doc,
                blk["text"],
                ctx,
                align=WD_ALIGN_PARAGRAPH.LEFT if blk.get("left") else WD_ALIGN_PARAGRAPH.JUSTIFY,
                space_after=blk.get("space_after", 6),
                italic=blk.get("italic", False),
            )
        elif btype == "list":
            ordered = blk.get("ordered", False)
            for idx, item in enumerate(blk["items"], start=1):
                prefix = f"{idx}." if ordered else None
                add_bullet_item(doc, item, ctx, ordered_prefix=prefix)
        elif btype == "eq":
            add_equation_block(doc, blk["formula"], blk["number"])
        elif btype == "table":
            add_table_block(
                doc,
                blk["title"],
                blk["headers"],
                blk["rows"],
                blk["source"],
                ctx,
                col_widths_cm=blk.get("widths"),
            )
        elif btype == "figure":
            img_p = _resolve_asset_path(blk["path"], base_dir)
            add_figure_block(
                doc,
                img_p,
                blk["caption"],
                blk["source"],
                ctx,
                width_cm=blk.get("width_cm", 14.5),
            )
        elif btype == "code":
            add_code_listing_block(doc, blk["title"], blk["code"], blk["source"], ctx)
        elif btype == "page_break":
            doc.add_page_break()
        else:
            raise ValueError(f"Tipo de bloque no soportado: {btype}")


def assemble_document(
    data: dict[str, Any],
    base_dir: Path,
    page_map: dict[str, str] | None = None,
) -> tuple[Document, BuildContext]:
    """Construye la estructura completa de secciones OOXML de la tesina."""
    doc = Document()
    configure_styles(doc)
    enable_update_fields_on_open(doc)
    ctx = BuildContext()
    meta = data["meta"]

    # Precalcular listas exactas para Tabla e Indice en Pasada 1 o 2
    saved_toc = data.get("_cached_toc")
    saved_tables = data.get("_cached_tables")
    saved_figures = data.get("_cached_figures")

    # SECCION 1: Portada, Autorizaciones, Agradecimientos, Dedicatorias (SIN numeracion)
    sec1 = doc.sections[0]
    apply_uaa_margins(sec1)
    clear_footer(sec1)

    logo = _resolve_asset_path(meta["logo"], base_dir)
    render_cover(doc, meta, logo)
    render_authorizations_page(doc, meta, ctx)

    add_unnumbered_section_title(
        doc,
        "Agradecimientos",
        align=WD_ALIGN_PARAGRAPH.LEFT,
        page_break_before=True,
    )
    for p_txt in data["agradecimientos"]:
        add_body_paragraph(doc, p_txt, ctx)

    add_unnumbered_section_title(
        doc,
        "Dedicatorias",
        align=WD_ALIGN_PARAGRAPH.LEFT,
        page_break_before=True,
    )
    for p_txt in data["dedicatorias"]:
        add_body_paragraph(doc, p_txt, ctx)

    # SECCION 2: Indices, Acronimos, Resumen y Abstract (CON numeracion arabiga abajo a la derecha desde 1)
    sec2 = doc.add_section()
    apply_uaa_margins(sec2)
    setup_arabic_footer(sec2, start_at=1, link_previous=False)

    def apply_map(entries: list[TocEntry]) -> list[TocEntry]:
        if not page_map:
            return entries
        out = []
        for e in entries:
            e_copy = copy.copy(e)
            e_copy.page = page_map.get(e.bookmark, page_map.get(e.label, e.page))
            out.append(e_copy)
        return out

    add_toc_block(doc, "Índice General", r'TOC \o "1-3" \h \z \u', apply_map(saved_toc or []))
    doc.add_page_break()
    add_toc_block(doc, "Índice de Tablas", r'TOC \h \z \c "Tabla"', apply_map(saved_tables or []))
    doc.add_page_break()
    add_toc_block(doc, "Índice de Figuras", r'TOC \h \z \c "Figura"', apply_map(saved_figures or []))

    render_acronyms_table(doc, data["acronimos"], ctx, page_break_before=True)

    add_unnumbered_section_title(
        doc,
        "Resumen",
        align=WD_ALIGN_PARAGRAPH.LEFT,
        page_break_before=True,
    )
    for p_txt in data["resumen"]["parrafos"]:
        add_body_paragraph(doc, p_txt, ctx)
    p_kw = doc.add_paragraph()
    p_kw.paragraph_format.line_spacing = 1.5
    r_kl = p_kw.add_run("Palabras clave: ")
    set_run_font(r_kl, size_pt=BODY_PT, bold=True)
    r_kv = p_kw.add_run(data["resumen"]["palabras_clave"])
    set_run_font(r_kv, size_pt=BODY_PT)

    add_unnumbered_section_title(
        doc,
        "Abstract",
        align=WD_ALIGN_PARAGRAPH.LEFT,
        page_break_before=True,
    )
    for p_txt in data["abstract"]["parrafos"]:
        add_body_paragraph(doc, p_txt, ctx)
    p_akw = doc.add_paragraph()
    p_akw.paragraph_format.line_spacing = 1.5
    r_akl = p_akw.add_run("Keywords: ")
    set_run_font(r_akl, size_pt=BODY_PT, bold=True)
    r_akv = p_akw.add_run(data["abstract"]["keywords"])
    set_run_font(r_akv, size_pt=BODY_PT)

    # SECCION 3: Introduccion, Capitulos I..VI y Referencias (numeracion arabiga continua)
    sec3 = doc.add_section()
    apply_uaa_margins(sec3)
    setup_arabic_footer(sec3, start_at=None, link_previous=True)

    render_blocks(doc, data["cuerpo"], ctx, base_dir)

    add_heading_tracked(doc, "Referencias", 1, ctx, track_in_toc=True, page_break_before=True)
    for ref_txt in data["referencias"]:
        add_apa_reference(doc, ref_txt)

    # SECCION 4: Anexos (sin numeracion arabiga)
    sec4 = doc.add_section()
    apply_uaa_margins(sec4)
    clear_footer(sec4)

    render_blocks(doc, data["anexos"], ctx, base_dir)

    write_footnotes_part(doc, ctx.footnotes)
    return doc, ctx


def find_libreoffice() -> str:
    """Localiza el ejecutable de LibreOffice en Linux, macOS o Windows."""
    for cand in ("libreoffice", "soffice"):
        found = shutil.which(cand)
        if found:
            return found
    for win_path in (
        Path("C:/Program Files/LibreOffice/program/soffice.exe"),
        Path("C:/Program Files (x86)/LibreOffice/program/soffice.exe"),
        Path("/Applications/LibreOffice.app/Contents/MacOS/soffice"),
    ):
        if win_path.exists():
            return str(win_path)
    raise FileNotFoundError(
        "No se encontro LibreOffice en el sistema. Instala LibreOffice para compilar PDF e indices."
    )


def convert_to_pdf_libreoffice(docx_path: Path, out_dir: Path) -> Path:
    """Convierte el documento DOCX a PDF utilizando LibreOffice headless con perfil aislado."""
    lo_bin = find_libreoffice()
    with tempfile.TemporaryDirectory(prefix="lo_uaa_") as profile_dir:
        env = os.environ.copy()
        if os.name != "nt":
            env["HOME"] = profile_dir
        cmd = [
            lo_bin,
            f"-env:UserInstallation={Path(profile_dir).as_uri()}",
            "--headless",
            "--norestore",
            "--convert-to",
            "pdf",
            "--outdir",
            str(out_dir),
            str(docx_path),
        ]
        res = subprocess.run(cmd, check=True, capture_output=True, text=True, env=env)
    pdf_path = out_dir / f"{docx_path.stem}.pdf"
    if not pdf_path.exists():
        raise RuntimeError(f"LibreOffice no genero PDF: {res.stdout}\n{res.stderr}")
    return pdf_path


def extract_pdf_pages_text(pdf_path: Path) -> list[str]:
    """Extrae el texto por pagina de un PDF usando pdftotext (form-feed separado)."""
    if not shutil.which("pdftotext"):
        raise FileNotFoundError("No se encontro 'pdftotext' (paquete poppler-utils).")
    res = subprocess.run(
        ["pdftotext", "-layout", str(pdf_path), "-"],
        check=True,
        capture_output=True,
        text=True,
    )
    pages = res.stdout.split("\x0c")
    if pages and not pages[-1].strip():
        pages.pop()
    return pages


def _norm_ws(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()


def compute_exact_page_map(pdf_path: Path, entries: list[TocEntry]) -> dict[str, str]:
    """Calcula la pagina arabiga exacta impresa en cada entrada de TOC, Tablas y Figuras."""
    pages = extract_pdf_pages_text(pdf_path)

    # Localizar primera pagina de Seccion 2 ("Índice General") y primera pagina de Anexos
    idx_start = None
    anexos_start = len(pages)
    search_floor = 0
    for i, txt in enumerate(pages):
        n = _norm_ws(txt)
        if idx_start is None and "índice general" in n:
            idx_start = i
        if idx_start is not None and "lista de acrónimos" in n and search_floor == 0:
            search_floor = i + 1

    if idx_start is None:
        raise RuntimeError("No se localizo 'Índice General' en el PDF de Pasada 1.")
    if search_floor == 0:
        search_floor = idx_start + 1

    # Detectar donde inicia la Seccion 4 (Anexos sin numeracion arabiga) despues de Referencias
    saw_refs = False
    for i in range(search_floor, len(pages)):
        n = _norm_ws(pages[i])
        if n.startswith("referencias") or "referencias " in n[:40]:
            saw_refs = True
        elif saw_refs and (n.startswith("anexo a") or n.startswith("anexos")):
            anexos_start = i
            break

    # Extraer numero impreso real de pie de pagina o calculo relativo (i - idx_start + 1)
    def arabic_page(page_idx: int) -> str:
        lines = [ln.strip() for ln in pages[page_idx].splitlines() if ln.strip()]
        if lines and lines[-1].isdigit():
            return lines[-1]
        return str(page_idx - idx_start + 1)

    norm_pages = [_norm_ws(txt) for txt in pages]
    page_map: dict[str, str] = {}

    last_found_heading = search_floor
    last_found_tbl = search_floor
    last_found_fig = search_floor

    for entry in entries:
        needle = _norm_ws(entry.label)
        # Permitir coincidencias robustas con el inicio del titulo si hay saltos de linea
        short_needle = needle[:55]
        start_from = {
            "heading": last_found_heading,
            "table": last_found_tbl,
            "figure": last_found_fig,
        }[entry.kind]

        found_idx = None
        for p_idx in range(start_from, len(norm_pages)):
            # Los Anexos si entran al Indice General muestran "Anexo" o su letra, pero respetamos rango
            if needle in norm_pages[p_idx] or short_needle in norm_pages[p_idx]:
                found_idx = p_idx
                break

        if found_idx is None:
            for p_idx in range(search_floor, len(norm_pages)):
                if short_needle in norm_pages[p_idx]:
                    found_idx = p_idx
                    break

        if found_idx is not None:
            if found_idx >= anexos_start:
                page_map[entry.bookmark] = "Anexo"
            else:
                page_map[entry.bookmark] = arabic_page(found_idx)
            if entry.kind == "heading":
                last_found_heading = found_idx
            elif entry.kind == "table":
                last_found_tbl = found_idx
            else:
                last_found_fig = found_idx
        else:
            page_map[entry.bookmark] = "—"

    return page_map


def optimize_image_if_needed(src: Path, dst: Path, max_width: int = 1600) -> Path:
    """Copia o reescala imagenes manteniendo nitidez y peso ligero debajo de 20 MB."""
    with Image.open(src) as im:
        if im.width > max_width:
            ratio = max_width / im.width
            im = im.resize((max_width, int(im.height * ratio)), Image.Resampling.LANCZOS)
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.save(dst, format="PNG", optimize=True)
    return dst


def load_data_module(path: Path) -> dict[str, Any]:
    """Carga el modulo de datos de la tesina de forma dinamica."""
    if str(path.parent) not in sys.path:
        sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location("tesina_data", str(path))
    if spec is None or spec.loader is None:
        raise ImportError(f"No se pudo cargar {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.get_tesina_data()


def forge(data_path: Path, out_docx: Path, desktop_copy: Path | None = None) -> tuple[Path, Path]:
    """Ejecuta forjado en dos pasadas para sincronizar indices exactos en DOCX y PDF."""
    data_resolved = data_path.resolve()
    base_dir = data_resolved.parent
    out_docx.parent.mkdir(parents=True, exist_ok=True)
    raw_data = load_data_module(data_resolved)

    # Pasada 0 (descubrimiento exacto de lista de encabezados, tablas y figuras)
    _, scout_ctx = assemble_document(copy.deepcopy(raw_data), base_dir)
    headings = [e for e in scout_ctx.toc_entries if e.kind == "heading"]
    tables = [e for e in scout_ctx.toc_entries if e.kind == "table"]
    figures = [e for e in scout_ctx.toc_entries if e.kind == "figure"]

    pass1_data = copy.deepcopy(raw_data)
    pass1_data["_cached_toc"] = headings
    pass1_data["_cached_tables"] = tables
    pass1_data["_cached_figures"] = figures

    pass1_doc, pass1_ctx = assemble_document(pass1_data, base_dir)
    pass1_docx = out_docx.parent / f".{out_docx.stem}.pass1.docx"
    pass1_doc.save(str(pass1_docx))
    pass1_pdf = convert_to_pdf_libreoffice(pass1_docx, out_docx.parent)

    page_map = compute_exact_page_map(pass1_pdf, pass1_ctx.toc_entries)

    # Pasada 2 (inyeccion exacta de paginas calculadas)
    pass2_data = copy.deepcopy(raw_data)
    pass2_data["_cached_toc"] = [e for e in pass1_ctx.toc_entries if e.kind == "heading"]
    pass2_data["_cached_tables"] = [e for e in pass1_ctx.toc_entries if e.kind == "table"]
    pass2_data["_cached_figures"] = [e for e in pass1_ctx.toc_entries if e.kind == "figure"]

    final_doc, _ = assemble_document(pass2_data, base_dir, page_map=page_map)
    final_doc.save(str(out_docx))
    final_pdf = convert_to_pdf_libreoffice(out_docx, out_docx.parent)

    # Pasada 3 (verificacion de punto fijo: recalcular sobre final_pdf y regenerar si algun indice cambio de pagina)
    page_map_2 = compute_exact_page_map(final_pdf, pass1_ctx.toc_entries)
    if page_map_2 != page_map:
        pass3_data = copy.deepcopy(raw_data)
        pass3_data["_cached_toc"] = pass2_data["_cached_toc"]
        pass3_data["_cached_tables"] = pass2_data["_cached_tables"]
        pass3_data["_cached_figures"] = pass2_data["_cached_figures"]
        final_doc_3, _ = assemble_document(pass3_data, base_dir, page_map=page_map_2)
        final_doc_3.save(str(out_docx))
        final_pdf = convert_to_pdf_libreoffice(out_docx, out_docx.parent)

    # Limpiar temporales de pasada 1
    for tmp in (pass1_docx, pass1_pdf):
        if tmp.exists():
            tmp.unlink()

    if desktop_copy is not None:
        desktop_copy.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(out_docx, desktop_copy)

    return out_docx, final_pdf


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: forjar_tesina_uaa.py <tesina_data.py> <salida.docx> [copia_escritorio.docx]")
        sys.exit(1)
    d_path = Path(sys.argv[1]).resolve()
    o_docx = Path(sys.argv[2]).resolve()
    d_copy = Path(sys.argv[3]).resolve() if len(sys.argv) > 3 else None
    docx_res, pdf_res = forge(d_path, o_docx, d_copy)
    print(f"DOCX generado: {docx_res} ({docx_res.stat().st_size / 1024:.1f} KB)")
    print(f"PDF generado:  {pdf_res} ({pdf_res.stat().st_size / 1024:.1f} KB)")
