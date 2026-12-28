#!/usr/bin/env python3
"""Generate a Microsoft Word (.docx) thesis template compliant with HVQY BSNT
Regulation (Phu luc V, Decision dated 08/8/2016 of Military Medical University).

Provides reusable, Word-native styling and automation helpers:
- Zero Theme Drift: locks theme1.xml, docDefaults, and all Word styles to Times New Roman 14 pt.
- Full 15-style HVQY Quick Style set (Normal, Heading 1-4, HVQY_PhanChinh, Caption,
  HVQY_TenHinh, HVQY_Nguon, HVQY_GachDauDong, HVQY_NoiDungBang, HVQY_TLTK,
  TOC 1-3, Table of Figures, Header).
- Native Multilevel List linked to Heading 1-4 (Chuong 1. / 1.1. / 1.1.1. / 1.1.1.1.).
- Native Word Caption fields (STYLEREF 1 \\s + SEQ), Bookmarks + Cross-references (REF),
  and dynamic Table of Contents / Table of Figures (TOC \\c "Bang" / "Bieu do" / "Hinh" / "So do").
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Iterable, Optional
from xml.sax.saxutils import escape as _xml_escape

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"

# Word maps multi-word Vietnamese Caption labels to underscore SEQ identifiers
# while keeping spaces in TOC \c "<label>" switches.
SEQ_ID_MAP: dict[str, str] = {
    "Bảng": "Bảng",
    "Biểu đồ": "Biểu_đồ",
    "Hình": "Hình",
    "Sơ đồ": "Sơ_đồ",
}

SECTPR_ORDER = [
    "footnotePr",
    "endnotePr",
    "type",
    "pgSz",
    "pgMar",
    "paperSrc",
    "pgBorders",
    "lnNumType",
    "pgNumType",
    "cols",
    "formProt",
    "vAlign",
    "noEndnote",
    "titlePg",
    "textDirection",
    "bidi",
    "rtlGutter",
    "docGrid",
    "printerSettings",
    "sectPrChange",
]

# Track globally unique bookmark IDs per Document instance
_BOOKMARK_COUNTERS: dict[int, int] = {}


def _next_bookmark_id(doc: Document) -> int:
    key = id(doc)
    val = _BOOKMARK_COUNTERS.get(key, 100) + 1
    _BOOKMARK_COUNTERS[key] = val
    return val


def insert_sectpr_element(sect_pr, new_el, local_name: str) -> None:
    """Insert an OOXML element into w:sectPr in schema-valid order."""
    existing = sect_pr.find(qn(f"w:{local_name}"))
    if existing is not None:
        sect_pr.remove(existing)
    target_idx = SECTPR_ORDER.index(local_name)
    for child in list(sect_pr):
        tag_local = child.tag.split("}")[-1]
        if tag_local in SECTPR_ORDER and SECTPR_ORDER.index(tag_local) > target_idx:
            child.addprevious(new_el)
            return
    sect_pr.append(new_el)


def configure_a4_margins(section) -> None:
    """Apply HVQY A4 dimensions and mandatory margins (3.0 / 3.0 / 3.5 / 2.0 cm)."""
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(3.0)
    section.bottom_margin = Cm(3.0)
    section.left_margin = Cm(3.5)
    section.right_margin = Cm(2.0)
    section.header_distance = Cm(1.5)
    section.footer_distance = Cm(1.5)


def set_page_border(section, enabled: bool) -> None:
    """Add or clear single-line page border box (for Cover and Sub-cover)."""
    sect_pr = section._sectPr
    existing = sect_pr.find(qn("w:pgBorders"))
    if existing is not None:
        sect_pr.remove(existing)
    if not enabled:
        return
    pg_borders = OxmlElement("w:pgBorders")
    pg_borders.set(qn("w:offsetFrom"), "page")
    for edge in ("top", "left", "bottom", "right"):
        b = OxmlElement(f"w:{edge}")
        b.set(qn("w:val"), "single")
        b.set(qn("w:sz"), "12")
        b.set(qn("w:space"), "24")
        b.set(qn("w:color"), "000000")
        pg_borders.append(b)
    insert_sectpr_element(sect_pr, pg_borders, "pgBorders")


def set_page_number_start(section, start: int = 1) -> None:
    """Configure Arabic page numbering starting at `start`."""
    pg_num_type = OxmlElement("w:pgNumType")
    pg_num_type.set(qn("w:fmt"), "decimal")
    pg_num_type.set(qn("w:start"), str(start))
    insert_sectpr_element(section._sectPr, pg_num_type, "pgNumType")


def set_run_font(run, font_name: str = "Times New Roman") -> None:
    """Set explicit Times New Roman across ascii/hAnsi/cs/eastAsia and clear theme attrs."""
    run.font.name = font_name
    r_pr = run._r.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.insert(0, r_fonts)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if qn(attr) in r_fonts.attrib:
            del r_fonts.attrib[qn(attr)]
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        r_fonts.set(qn(attr), font_name)


def style_run(
    run,
    *,
    size: float = 14,
    bold: bool = False,
    italic: bool = False,
    color: RGBColor = RGBColor(0, 0, 0),
) -> None:
    """Apply explicit run-level formatting (reserved for covers, spine, or explicit overrides)."""
    set_run_font(run, "Times New Roman")
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color


def add_word_field(
    p,
    instr: str,
    placeholder: str = "",
    *,
    bold: Optional[bool] = None,
    italic: Optional[bool] = None,
    size: Optional[float] = None,
) -> None:
    """Append a native OOXML complex field (begin -> instrText -> separate -> result -> end).

    Inherits paragraph Style cleanly unless bold/italic/size is explicitly overridden.
    """
    parts = [
        ("begin", None),
        ("instr", f" {instr.strip()} "),
        ("separate", None),
        ("text", placeholder),
        ("end", None),
    ]
    for kind, val in parts:
        r = p.add_run()
        if bold is not None:
            r.bold = bold
        if italic is not None:
            r.italic = italic
        if size is not None:
            r.font.size = Pt(size)
        if kind in ("begin", "separate", "end"):
            fc = OxmlElement("w:fldChar")
            fc.set(qn("w:fldCharType"), kind)
            r._r.append(fc)
        elif kind == "instr":
            it = OxmlElement("w:instrText")
            it.set(qn("xml:space"), "preserve")
            it.text = val
            r._r.append(it)
        elif kind == "text" and val:
            r.text = val


def add_top_center_page_number(section) -> None:
    """Place centered Times New Roman 14 pt PAGE field in the header using Header style."""
    section.different_first_page_header_footer = False
    header = section.header
    header.is_linked_to_previous = False
    p = header.paragraphs[0] if header.paragraphs else header.add_paragraph()
    p.text = ""
    p.style = "Header"
    add_word_field(p, "PAGE", "1")


def clear_header_footer(section) -> None:
    """Disconnect and empty header/footer so front matter has no page numbers."""
    section.different_first_page_header_footer = False
    for part in (section.header, section.footer):
        part.is_linked_to_previous = False
        for p in part.paragraphs:
            p.text = ""


# ---------------------------------------------------------------------------
# Theme Lock + Full HVQY Style System + Multilevel Heading Numbering
# ---------------------------------------------------------------------------

def lock_theme_fonts(doc: Document, font_name: str = "Times New Roman") -> None:
    """Replace Office majorFont/minorFont latin & cs in word/theme/theme1.xml."""
    for part in doc.part.package.parts:
        if str(part.partname).endswith("theme1.xml"):
            xml_str = part.blob.decode("utf-8", errors="replace")

            def _patch_font_group(match: re.Match) -> str:
                block = match.group(0)
                block = re.sub(
                    r'<a:latin\s+typeface="[^"]*"\s*/>',
                    f'<a:latin typeface="{font_name}"/>',
                    block,
                )
                block = re.sub(
                    r'<a:cs\s+typeface="[^"]*"\s*/>',
                    f'<a:cs typeface="{font_name}"/>',
                    block,
                )
                return block

            xml_str = re.sub(r"<a:majorFont>.*?</a:majorFont>", _patch_font_group, xml_str, flags=re.S)
            xml_str = re.sub(r"<a:minorFont>.*?</a:minorFont>", _patch_font_group, xml_str, flags=re.S)
            part._blob = xml_str.encode("utf-8")


def _upsert_style_xml(styles_el, style_xml: str) -> None:
    """Replace an existing w:style by styleId or append a new one."""
    new_el = parse_xml(style_xml)
    sid = new_el.get(qn("w:styleId"))
    existing = styles_el.find(f"w:style[@w:styleId='{sid}']", {"w": W_NS})
    if existing is not None:
        existing.addprevious(new_el)
        styles_el.remove(existing)
    else:
        styles_el.append(new_el)


def _strip_all_theme_attrs(styles_el, font_name: str = "Times New Roman") -> None:
    """Remove *Theme and themeColor attributes from every style in styles.xml."""
    for rf in styles_el.findall(".//" + qn("w:rFonts")):
        for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
            k = qn(f"w:{attr}")
            if k in rf.attrib:
                del rf.attrib[k]
        for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
            rf.set(qn(f"w:{attr}"), font_name)

    for col in styles_el.findall(".//" + qn("w:color")):
        for attr in ("themeColor", "themeTint", "themeShade"):
            k = qn(f"w:{attr}")
            if k in col.attrib:
                del col.attrib[k]
        if col.get(qn("w:val")) not in ("000000", "auto"):
            col.set(qn("w:val"), "000000")


def _rfonts_tag(font_name: str = "Times New Roman") -> str:
    return (
        f'<w:rFonts w:ascii="{font_name}" w:hAnsi="{font_name}" '
        f'w:eastAsia="{font_name}" w:cs="{font_name}"/>'
    )


def setup_hvqy_multilevel_headings(doc: Document, chapter_start: int = 1) -> int:
    """Create a 4-level HVQY Multilevel List linked to Heading1..Heading4.

    Levels:
    - Level 0 (Heading 1): "Chương %1." (starts at `chapter_start`)
    - Level 1 (Heading 2): "%1.%2."
    - Level 2 (Heading 3): "%1.%2.%3."
    - Level 3 (Heading 4): "%1.%2.%3.%4."
    Returns the allocated w:numId.
    """
    num_part = doc.part.numbering_part
    num_el = num_part.numbering_definitions._numbering
    existing_abs = [int(el.get(qn("w:abstractNumId"))) for el in num_el.findall(qn("w:abstractNum"))]
    existing_num = [int(el.get(qn("w:numId"))) for el in num_el.findall(qn("w:num"))]
    abs_id = (max(existing_abs) + 1) if existing_abs else 10
    num_id = (max(existing_num) + 1) if existing_num else 10

    rf = _rfonts_tag()
    abs_xml = f"""
    <w:abstractNum {nsdecls("w")} w:abstractNumId="{abs_id}">
      <w:multiLevelType w:val="multilevel"/>
      <w:lvl w:ilvl="0">
        <w:start w:val="{chapter_start}"/>
        <w:numFmt w:val="decimal"/>
        <w:pStyle w:val="Heading1"/>
        <w:suff w:val="space"/>
        <w:lvlText w:val="Chương %1."/>
        <w:lvlJc w:val="left"/>
        <w:rPr>{rf}<w:b/><w:bCs/><w:i w:val="0"/><w:iCs w:val="0"/><w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr>
      </w:lvl>
      <w:lvl w:ilvl="1">
        <w:start w:val="1"/>
        <w:numFmt w:val="decimal"/>
        <w:pStyle w:val="Heading2"/>
        <w:suff w:val="space"/>
        <w:lvlText w:val="%1.%2."/>
        <w:lvlJc w:val="left"/>
        <w:rPr>{rf}<w:b/><w:bCs/><w:i w:val="0"/><w:iCs w:val="0"/><w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr>
      </w:lvl>
      <w:lvl w:ilvl="2">
        <w:start w:val="1"/>
        <w:numFmt w:val="decimal"/>
        <w:pStyle w:val="Heading3"/>
        <w:suff w:val="space"/>
        <w:lvlText w:val="%1.%2.%3."/>
        <w:lvlJc w:val="left"/>
        <w:rPr>{rf}<w:b/><w:bCs/><w:i/><w:iCs/><w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr>
      </w:lvl>
      <w:lvl w:ilvl="3">
        <w:start w:val="1"/>
        <w:numFmt w:val="decimal"/>
        <w:pStyle w:val="Heading4"/>
        <w:suff w:val="space"/>
        <w:lvlText w:val="%1.%2.%3.%4."/>
        <w:lvlJc w:val="left"/>
        <w:rPr>{rf}<w:b w:val="0"/><w:bCs w:val="0"/><w:i/><w:iCs/><w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr>
      </w:lvl>
    </w:abstractNum>
    """
    num_xml = f"""
    <w:num {nsdecls("w")} w:numId="{num_id}">
      <w:abstractNumId w:val="{abs_id}"/>
    </w:num>
    """
    first_num = num_el.find(qn("w:num"))
    if first_num is not None:
        first_num.addprevious(parse_xml(abs_xml))
    else:
        num_el.append(parse_xml(abs_xml))
    num_el.append(parse_xml(num_xml))
    return num_id


def configure_document_styles(doc: Document, *, chapter_start: int = 1, enable_update_fields: bool = True) -> int:
    """Install the complete HVQY Word Style system with zero theme drift and Multilevel Headings.

    Returns the Multilevel List w:numId linked to Heading 1..4.
    """
    lock_theme_fonts(doc, "Times New Roman")
    num_id = setup_hvqy_multilevel_headings(doc, chapter_start=chapter_start)

    styles_el = doc.styles.element
    rf = _rfonts_tag()

    # 1. Replace w:docDefaults cleanly (Times New Roman 14 pt, #000000, 1.5 lines, vi-VN)
    new_defaults = parse_xml(f"""
    <w:docDefaults {nsdecls("w")}>
      <w:rPrDefault>
        <w:rPr>
          {rf}
          <w:color w:val="000000"/>
          <w:sz w:val="28"/>
          <w:szCs w:val="28"/>
          <w:lang w:val="vi-VN" w:eastAsia="vi-VN" w:bidi="ar-SA"/>
        </w:rPr>
      </w:rPrDefault>
      <w:pPrDefault>
        <w:pPr>
          <w:spacing w:before="0" w:after="120" w:line="360" w:lineRule="auto"/>
        </w:pPr>
      </w:pPrDefault>
    </w:docDefaults>
    """)
    old_defaults = styles_el.find(qn("w:docDefaults"))
    if old_defaults is not None:
        old_defaults.addprevious(new_defaults)
        styles_el.remove(old_defaults)
    else:
        styles_el.insert(0, new_defaults)

    # 2. Sweep all inherited template styles to strip theme fonts/colors
    _strip_all_theme_attrs(styles_el, "Times New Roman")

    # 3. Upsert all 15 HVQY styles (+ linked Character styles so Ribbon previews match 100%)
    style_defs = [
        # Normal: Body prose (Times New Roman 14 pt, Justify, 1.5 lines, 1.0 cm first-line indent, widowControl)
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:default="1" w:styleId="Normal">
          <w:name w:val="Normal"/>
          <w:uiPriority w:val="0"/>
          <w:qFormat/>
          <w:pPr>
            <w:widowControl/>
            <w:spacing w:before="0" w:after="120" w:line="360" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="567"/>
            <w:jc w:val="both"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        # HVQY_PhanChinh: Unnumbered Level-1 sections (DAT VAN DE, KET LUAN, KIEN NGHI, TLTK, PHU LUC)
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:customStyle="1" w:styleId="HVQY_PhanChinh">
          <w:name w:val="HVQY_PhanChinh"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="Normal"/>
          <w:uiPriority w:val="8"/>
          <w:qFormat/>
          <w:pPr>
            <w:keepNext/><w:keepLines/>
            <w:spacing w:before="120" w:after="240" w:line="360" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="0"/>
            <w:jc w:val="center"/>
            <w:outlineLvl w:val="0"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b/><w:bCs/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        # Heading 1 + Heading1Char (Multilevel Level 0: "Chương 1.")
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:styleId="Heading1">
          <w:name w:val="heading 1"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="Normal"/>
          <w:link w:val="Heading1Char"/>
          <w:uiPriority w:val="9"/>
          <w:qFormat/>
          <w:pPr>
            <w:keepNext/><w:keepLines/>
            <w:numPr><w:ilvl w:val="0"/><w:numId w:val="{num_id}"/></w:numPr>
            <w:spacing w:before="120" w:after="240" w:line="360" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="0"/>
            <w:jc w:val="center"/>
            <w:outlineLvl w:val="0"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b/><w:bCs/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        f"""
        <w:style {nsdecls("w")} w:type="character" w:customStyle="1" w:styleId="Heading1Char">
          <w:name w:val="Heading 1 Char"/>
          <w:basedOn w:val="DefaultParagraphFont"/>
          <w:link w:val="Heading1"/>
          <w:uiPriority w:val="9"/>
          <w:rPr>
            {rf}
            <w:b/><w:bCs/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        # Heading 2 + Heading2Char (Multilevel Level 1: "1.1.")
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:styleId="Heading2">
          <w:name w:val="heading 2"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="Normal"/>
          <w:link w:val="Heading2Char"/>
          <w:uiPriority w:val="9"/>
          <w:qFormat/>
          <w:pPr>
            <w:keepNext/><w:keepLines/>
            <w:numPr><w:ilvl w:val="1"/><w:numId w:val="{num_id}"/></w:numPr>
            <w:spacing w:before="200" w:after="120" w:line="360" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="0"/>
            <w:jc w:val="left"/>
            <w:outlineLvl w:val="1"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b/><w:bCs/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        f"""
        <w:style {nsdecls("w")} w:type="character" w:customStyle="1" w:styleId="Heading2Char">
          <w:name w:val="Heading 2 Char"/>
          <w:basedOn w:val="DefaultParagraphFont"/>
          <w:link w:val="Heading2"/>
          <w:uiPriority w:val="9"/>
          <w:rPr>
            {rf}
            <w:b/><w:bCs/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        # Heading 3 + Heading3Char (Multilevel Level 2: "1.1.1." Bold Italic)
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:styleId="Heading3">
          <w:name w:val="heading 3"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="Normal"/>
          <w:link w:val="Heading3Char"/>
          <w:uiPriority w:val="9"/>
          <w:qFormat/>
          <w:pPr>
            <w:keepNext/><w:keepLines/>
            <w:numPr><w:ilvl w:val="2"/><w:numId w:val="{num_id}"/></w:numPr>
            <w:spacing w:before="160" w:after="80" w:line="360" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="0"/>
            <w:jc w:val="left"/>
            <w:outlineLvl w:val="2"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b/><w:bCs/><w:i/><w:iCs/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        f"""
        <w:style {nsdecls("w")} w:type="character" w:customStyle="1" w:styleId="Heading3Char">
          <w:name w:val="Heading 3 Char"/>
          <w:basedOn w:val="DefaultParagraphFont"/>
          <w:link w:val="Heading3"/>
          <w:uiPriority w:val="9"/>
          <w:rPr>
            {rf}
            <w:b/><w:bCs/><w:i/><w:iCs/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        # Heading 4 + Heading4Char (Multilevel Level 3: "1.1.1.1." Regular Italic)
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:styleId="Heading4">
          <w:name w:val="heading 4"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="Normal"/>
          <w:link w:val="Heading4Char"/>
          <w:uiPriority w:val="9"/>
          <w:qFormat/>
          <w:pPr>
            <w:keepNext/><w:keepLines/>
            <w:numPr><w:ilvl w:val="3"/><w:numId w:val="{num_id}"/></w:numPr>
            <w:spacing w:before="120" w:after="80" w:line="360" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="0"/>
            <w:jc w:val="left"/>
            <w:outlineLvl w:val="3"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i/><w:iCs/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        f"""
        <w:style {nsdecls("w")} w:type="character" w:customStyle="1" w:styleId="Heading4Char">
          <w:name w:val="Heading 4 Char"/>
          <w:basedOn w:val="DefaultParagraphFont"/>
          <w:link w:val="Heading4"/>
          <w:uiPriority w:val="9"/>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i/><w:iCs/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        # Caption: Default for Word Insert Caption & Table Captions (14 pt Regular Black, Left, keepNext)
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:styleId="Caption">
          <w:name w:val="caption"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="Normal"/>
          <w:uiPriority w:val="10"/>
          <w:qFormat/>
          <w:pPr>
            <w:keepNext/>
            <w:spacing w:before="160" w:after="80" w:line="360" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="0"/>
            <w:jc w:val="left"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        # HVQY_TenHinh: Figure / Chart / Flowchart Captions placed below object (Centered, basedOn Caption)
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:customStyle="1" w:styleId="HVQY_TenHinh">
          <w:name w:val="HVQY_TenHinh"/>
          <w:basedOn w:val="Caption"/>
          <w:next w:val="Normal"/>
          <w:uiPriority w:val="11"/>
          <w:qFormat/>
          <w:pPr>
            <w:keepNext w:val="0"/>
            <w:spacing w:before="80" w:after="160" w:line="360" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="0"/>
            <w:jc w:val="center"/>
          </w:pPr>
        </w:style>
        """,
        # HVQY_Nguon: Source citation below table/figure (12 pt Italic Center)
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:customStyle="1" w:styleId="HVQY_Nguon">
          <w:name w:val="HVQY_Nguon"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="Normal"/>
          <w:uiPriority w:val="12"/>
          <w:qFormat/>
          <w:pPr>
            <w:spacing w:before="40" w:after="200" w:line="288" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="0"/>
            <w:jc w:val="center"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i/><w:iCs/>
            <w:color w:val="000000"/><w:sz w:val="24"/><w:szCs w:val="24"/>
          </w:rPr>
        </w:style>
        """,
        # HVQY_GachDauDong: Vietnamese academic dash paragraph (Left 0 cm, First-line 1.0 cm matching Normal, widowControl)
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:customStyle="1" w:styleId="HVQY_GachDauDong">
          <w:name w:val="HVQY_GachDauDong"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="HVQY_GachDauDong"/>
          <w:uiPriority w:val="13"/>
          <w:qFormat/>
          <w:pPr>
            <w:widowControl/>
            <w:spacing w:before="0" w:after="80" w:line="360" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="567"/>
            <w:jc w:val="both"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        # HVQY_NoiDungBang: Table cell text (14 pt Regular, 1.2 lines, zero first-line indent)
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:customStyle="1" w:styleId="HVQY_NoiDungBang">
          <w:name w:val="HVQY_NoiDungBang"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="HVQY_NoiDungBang"/>
          <w:uiPriority w:val="14"/>
          <w:qFormat/>
          <w:pPr>
            <w:spacing w:before="40" w:after="40" w:line="288" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="0"/>
            <w:jc w:val="left"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        # HVQY_TLTK: Reference entry (14 pt Regular, Justify, 1.5 lines, 0.8 cm hanging indent)
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:customStyle="1" w:styleId="HVQY_TLTK">
          <w:name w:val="HVQY_TLTK"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="HVQY_TLTK"/>
          <w:uiPriority w:val="15"/>
          <w:qFormat/>
          <w:pPr>
            <w:spacing w:before="0" w:after="120" w:line="360" w:lineRule="auto"/>
            <w:ind w:left="454" w:hanging="454"/>
            <w:jc w:val="both"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        # TOC 1, TOC 2, TOC 3 (14 pt TNR, black, dot leader at 15.5 cm = 8788 twips, NO autoRedefine)
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:styleId="TOC1">
          <w:name w:val="toc 1"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="Normal"/>
          <w:uiPriority w:val="39"/>
          <w:unhideWhenUsed/>
          <w:pPr>
            <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="8788"/></w:tabs>
            <w:spacing w:before="40" w:after="60" w:line="312" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="0"/>
            <w:jc w:val="left"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b/><w:bCs/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:styleId="TOC2">
          <w:name w:val="toc 2"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="Normal"/>
          <w:uiPriority w:val="39"/>
          <w:unhideWhenUsed/>
          <w:pPr>
            <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="8788"/></w:tabs>
            <w:spacing w:before="0" w:after="40" w:line="312" w:lineRule="auto"/>
            <w:ind w:left="340" w:firstLine="0"/>
            <w:jc w:val="left"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:styleId="TOC3">
          <w:name w:val="toc 3"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="Normal"/>
          <w:uiPriority w:val="39"/>
          <w:unhideWhenUsed/>
          <w:pPr>
            <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="8788"/></w:tabs>
            <w:spacing w:before="0" w:after="40" w:line="312" w:lineRule="auto"/>
            <w:ind w:left="680" w:firstLine="0"/>
            <w:jc w:val="left"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        # Table of Figures (used automatically by TOC \c "Bảng"/"Biểu đồ"/"Hình"/"Sơ đồ")
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:styleId="TableofFigures">
          <w:name w:val="table of figures"/>
          <w:basedOn w:val="Normal"/>
          <w:next w:val="Normal"/>
          <w:uiPriority w:val="35"/>
          <w:unhideWhenUsed/>
          <w:pPr>
            <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="8788"/></w:tabs>
            <w:spacing w:before="0" w:after="60" w:line="312" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="0"/>
            <w:jc w:val="left"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        # Header & Footer + linked Char styles (14 pt TNR, centered, 1.0 line)
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:styleId="Header">
          <w:name w:val="header"/>
          <w:basedOn w:val="Normal"/>
          <w:link w:val="HeaderChar"/>
          <w:uiPriority w:val="99"/>
          <w:pPr>
            <w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="0"/>
            <w:jc w:val="center"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        f"""
        <w:style {nsdecls("w")} w:type="character" w:customStyle="1" w:styleId="HeaderChar">
          <w:name w:val="Header Char"/>
          <w:basedOn w:val="DefaultParagraphFont"/>
          <w:link w:val="Header"/>
          <w:uiPriority w:val="99"/>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        f"""
        <w:style {nsdecls("w")} w:type="paragraph" w:styleId="Footer">
          <w:name w:val="footer"/>
          <w:basedOn w:val="Normal"/>
          <w:link w:val="FooterChar"/>
          <w:uiPriority w:val="99"/>
          <w:pPr>
            <w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>
            <w:ind w:left="0" w:firstLine="0"/>
            <w:jc w:val="center"/>
          </w:pPr>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        f"""
        <w:style {nsdecls("w")} w:type="character" w:customStyle="1" w:styleId="FooterChar">
          <w:name w:val="Footer Char"/>
          <w:basedOn w:val="DefaultParagraphFont"/>
          <w:link w:val="Footer"/>
          <w:uiPriority w:val="99"/>
          <w:rPr>
            {rf}
            <w:b w:val="0"/><w:bCs w:val="0"/><w:i w:val="0"/><w:iCs w:val="0"/>
            <w:color w:val="000000"/><w:sz w:val="28"/><w:szCs w:val="28"/>
          </w:rPr>
        </w:style>
        """,
        # Hyperlink: keep black, non-underlined inside TOC/TOF links
        f"""
        <w:style {nsdecls("w")} w:type="character" w:styleId="Hyperlink">
          <w:name w:val="Hyperlink"/>
          <w:basedOn w:val="DefaultParagraphFont"/>
          <w:uiPriority w:val="99"/>
          <w:unhideWhenUsed/>
          <w:rPr>
            {rf}
            <w:color w:val="000000"/>
            <w:u w:val="none"/>
          </w:rPr>
        </w:style>
        """,
    ]
    for sxml in style_defs:
        _upsert_style_xml(styles_el, sxml)

    # Optionally instruct Word to update fields on open (for fresh templates without EndNote)
    if enable_update_fields:
        settings_el = doc.settings.element
        if settings_el.find(qn("w:updateFields")) is None:
            uf = OxmlElement("w:updateFields")
            uf.set(qn("w:val"), "true")
            settings_el.append(uf)

    return num_id


# ---------------------------------------------------------------------------
# Caption, Cross-Reference, TOC & Table-of-Figures Helpers
# ---------------------------------------------------------------------------

def add_hvqy_caption(
    doc: Document,
    label: str,
    title: str,
    *,
    bookmark_name: Optional[str] = None,
    chapter_fallback: int = 1,
    seq_fallback: int = 1,
):
    """Insert a Word-native HVQY Caption using STYLEREF 1 \\s + SEQ fields.

    - `label`: one of 'Bảng', 'Biểu đồ', 'Hình', 'Sơ đồ'.
    - Table captions ('Bảng') use style 'Caption' (Left, keep_with_next).
    - Figure/Chart/Flowchart captions use style 'HVQY_TenHinh' (Center).
    - ALWAYS wraps '<label> X.Y' in a Word Bookmark (auto-generated if `bookmark_name`
      is omitted) so any paragraph in any chapter (including Bàn luận) can Cross-reference it.
      The assigned bookmark name is stored on `p._hvqy_bookmark`.
    """
    seq_id = SEQ_ID_MAP.get(label, label.replace(" ", "_"))
    style_name = "Caption" if label == "Bảng" else "HVQY_TenHinh"
    p = doc.add_paragraph(style=style_name)

    bm_id = _next_bookmark_id(doc)
    if not bookmark_name:
        safe_lbl = re.sub(r"[^A-Za-z0-9]+", "", seq_id.encode("ascii", "ignore").decode("ascii")) or "Cap"
        bookmark_name = f"_RefHVQY_{safe_lbl}_{bm_id}"

    bm_start = OxmlElement("w:bookmarkStart")
    bm_start.set(qn("w:id"), str(bm_id))
    bm_start.set(qn("w:name"), bookmark_name)
    p._p.append(bm_start)

    r_lbl = p.add_run(f"{label}\u00A0")
    r_lbl.bold = True
    add_word_field(p, r"STYLEREF 1 \s", str(chapter_fallback), bold=True)
    r_dot = p.add_run(".")
    r_dot.bold = True
    add_word_field(p, rf"SEQ {seq_id} \* ARABIC \s 1", str(seq_fallback), bold=True)

    bm_end = OxmlElement("w:bookmarkEnd")
    bm_end.set(qn("w:id"), str(bm_id))
    p._p.append(bm_end)

    r_sep = p.add_run(". ")
    r_sep.bold = True
    p.add_run(title.rstrip("."))
    p._hvqy_bookmark = bookmark_name
    return p


# ---------------------------------------------------------------------------
# Native Microsoft Word Equation (OMML m:oMathPara / m:oMath) Builders
# ---------------------------------------------------------------------------

M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
OMML_NS_DECL = f'xmlns:m="{M_NS}" xmlns:w="{W_NS}"'


def omml_run(text: str, *, normal: bool = False, size_pt: float = 14.0) -> str:
    """Build an OMML <m:r> math run in Cambria Math (italic math by default; upright if normal=True)."""
    sz = int(round(size_pt * 2))
    m_rpr = "<m:rPr><m:nor/></m:rPr>" if normal else ""
    return (
        f"<m:r>{m_rpr}"
        "<w:rPr>"
        '<w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math" w:cs="Cambria Math"/>'
        '<w:color w:val="000000"/>'
        f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>'
        "</w:rPr>"
        f'<m:t xml:space="preserve">{_xml_escape(text)}</m:t>'
        "</m:r>"
    )


def omml_frac(num_xml: str, den_xml: str) -> str:
    """Build a stacked vertical fraction (<m:f>)."""
    return f'<m:f><m:fPr><m:type m:val="bar"/></m:fPr><m:num>{num_xml}</m:num><m:den>{den_xml}</m:den></m:f>'


def omml_sqrt(inner_xml: str) -> str:
    """Build a square root radical (<m:rad>) with automatic overbar."""
    return f'<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/><m:e>{inner_xml}</m:e></m:rad>'


def omml_bar(inner_xml: str) -> str:
    """Build a mathematical overbar accent (e.g., p-bar)."""
    return f'<m:acc><m:accPr><m:chr m:val="&#x0304;"/></m:accPr><m:e>{inner_xml}</m:e></m:acc>'


def omml_sub(base_xml: str, sub_xml: str) -> str:
    return f"<m:sSub><m:e>{base_xml}</m:e><m:sub>{sub_xml}</m:sub></m:sSub>"


def omml_sup(base_xml: str, sup_xml: str) -> str:
    return f"<m:sSup><m:e>{base_xml}</m:e><m:sup>{sup_xml}</m:sup></m:sSup>"


def omml_sub_sup(base_xml: str, sub_xml: str, sup_xml: str) -> str:
    return f"<m:sSubSup><m:e>{base_xml}</m:e><m:sub>{sub_xml}</m:sub><m:sup>{sup_xml}</m:sup></m:sSubSup>"


def omml_delim(inner_xml: str, beg: str = "(", end: str = ")") -> str:
    """Build auto-scaling mathematical delimiters/brackets (<m:d>)."""
    return (
        f'<m:d><m:dPr><m:begChr m:val="{_xml_escape(beg)}"/><m:endChr m:val="{_xml_escape(end)}"/></m:dPr>'
        f"<m:e>{inner_xml}</m:e></m:d>"
    )


def add_hvqy_equation(doc: Document, omml_inner_xml: str, eq_number: Optional[str] = None) -> None:
    """Insert a centered native editable Microsoft Word Equation (OMML m:oMathPara, Cambria Math 14 pt).

    When `eq_number` (e.g. '(2.1)') is provided, uses a balanced 3-column borderless table
    [1.8 cm | 11.9 cm | 1.8 cm] so the equation stays mathematically centered in full Display
    mode while the equation number aligns cleanly against the right margin per HVQY 4.3.
    """
    omath_para_xml = f"<m:oMathPara {OMML_NS_DECL}><m:oMath>{omml_inner_xml}</m:oMath></m:oMathPara>"
    if eq_number:
        tbl = doc.add_table(rows=1, cols=3)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        remove_table_borders(tbl)
        tbl.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        widths = [Cm(1.8), Cm(11.9), Cm(1.8)]
        for idx, w in enumerate(widths):
            c = tbl.rows[0].cells[idx]
            c.width = w
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = c.paragraphs[0]
            p.style = "HVQY_NoiDungBang"
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.15
            if idx == 1:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p._p.append(parse_xml(omath_para_xml))
            elif idx == 2:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                p.add_run(eq_number)
    else:
        p = doc.add_paragraph(style="Normal")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(6)
        p._p.append(parse_xml(omath_para_xml))


def add_hvqy_cross_ref(p, bookmark_name: str, display_text: str) -> None:
    """Insert a live Word Cross-reference (REF _Ref... \\h \\* CHARFORMAT) inheriting prose formatting.

    Using \\* CHARFORMAT ensures the cross-reference renders in regular body text even though
    the bookmarked caption prefix ('Bảng 1.1') is bold.
    """
    add_word_field(p, rf"REF {bookmark_name} \h \* CHARFORMAT", display_text, bold=False)


# ---------------------------------------------------------------------------
# Table Border & Layout Utilities
# ---------------------------------------------------------------------------

def set_cell_borders(cell, **edges) -> None:
    """Configure individual borders on a table cell."""
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_borders = tc_pr.find(qn("w:tcBorders"))
    if tc_borders is None:
        tc_borders = OxmlElement("w:tcBorders")
        tc_pr.append(tc_borders)
    for edge in ("top", "left", "bottom", "right"):
        val = edges.get(edge)
        if val is None:
            continue
        el = tc_borders.find(qn(f"w:{edge}"))
        if el is None:
            el = OxmlElement(f"w:{edge}")
            tc_borders.append(el)
        if val == "none":
            el.set(qn("w:val"), "none")
        else:
            style_name, sz = val
            el.set(qn("w:val"), style_name)
            el.set(qn("w:sz"), str(sz))
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), "000000")


def remove_table_borders(table) -> None:
    tbl_pr = table._tbl.tblPr
    tbl_borders = tbl_pr.find(qn("w:tblBorders"))
    if tbl_borders is None:
        tbl_borders = OxmlElement("w:tblBorders")
        tbl_pr.append(tbl_borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = tbl_borders.find(qn(f"w:{edge}"))
        if el is None:
            el = OxmlElement(f"w:{edge}")
            tbl_borders.append(el)
        el.set(qn("w:val"), "none")


def set_grid_table_borders(table) -> None:
    tbl_pr = table._tbl.tblPr
    tbl_borders = tbl_pr.find(qn("w:tblBorders"))
    if tbl_borders is None:
        tbl_borders = OxmlElement("w:tblBorders")
        tbl_pr.append(tbl_borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = tbl_borders.find(qn(f"w:{edge}"))
        if el is None:
            el = OxmlElement(f"w:{edge}")
            tbl_borders.append(el)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "000000")


def add_p(
    doc: Document,
    text: str = "",
    *,
    align: Optional[WD_ALIGN_PARAGRAPH] = None,
    bold: Optional[bool] = None,
    italic: Optional[bool] = None,
    size: Optional[float] = None,
    space_before: Optional[float] = None,
    space_after: Optional[float] = None,
    first_line_indent: Optional[float] = None,
    left_indent: Optional[float] = None,
    line_spacing: Optional[float] = None,
    style: Optional[str] = None,
):
    """Add a paragraph using Word Styles cleanly; only set explicit overrides when passed."""
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    if align is not None:
        p.alignment = align
    if space_before is not None:
        p.paragraph_format.space_before = Pt(space_before)
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    if line_spacing is not None:
        if line_spacing == 1.5:
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        p.paragraph_format.line_spacing = line_spacing
    if first_line_indent is not None:
        p.paragraph_format.first_line_indent = Cm(first_line_indent)
    if left_indent is not None:
        p.paragraph_format.left_indent = Cm(left_indent)
    if text:
        run = p.add_run(text)
        if bold is not None:
            run.bold = bold
        if italic is not None:
            run.italic = italic
        if size is not None:
            run.font.size = Pt(size)
    return p


# ---------------------------------------------------------------------------
# Front Matter (Cover, Sub-cover, Declaration, Dynamic TOC, Abbreviations, Dynamic TOFs)
# ---------------------------------------------------------------------------

def add_ministry_header(doc: Document) -> None:
    """Two-column invisible header: BO GIAO DUC VA DAO TAO | BO QUOC PHONG."""
    tbl = doc.add_table(rows=1, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    remove_table_borders(tbl)
    tbl.autofit = False
    widths = [Cm(8.5), Cm(7.0)]
    labels = ["BỘ GIÁO DỤC VÀ ĐÀO TẠO", "BỘ QUỐC PHÒNG"]
    for idx, text in enumerate(labels):
        cell = tbl.rows[0].cells[idx]
        cell.width = widths[idx]
        p = cell.paragraphs[0]
        p.style = "HVQY_NoiDungBang"
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)
        p.add_run(text)


def add_cover_page(doc: Document, *, author: str, title: str, year: str) -> None:
    """4.5.1. Mau trang bia luan van co in chu nhu, kho giay A4."""
    add_ministry_header(doc)
    add_p(doc, "HỌC VIỆN QUÂN Y", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_line_indent=0, space_before=4, space_after=0, line_spacing=1.15)
    add_p(doc, "──────────", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=12, first_line_indent=0, space_before=0, space_after=48, line_spacing=1.0)
    add_p(doc, author.upper(), align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_line_indent=0, space_before=24, space_after=64, line_spacing=1.3)
    add_p(doc, title.upper(), align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=18, first_line_indent=0, space_before=12, space_after=64, line_spacing=1.4)
    add_p(doc, "LUẬN VĂN BÁC SĨ NỘI TRÚ", align=WD_ALIGN_PARAGRAPH.CENTER, bold=False, first_line_indent=0, space_before=36, space_after=96, line_spacing=1.3)
    add_p(doc, f"HÀ NỘI - {year}", align=WD_ALIGN_PARAGRAPH.CENTER, bold=False, first_line_indent=0, space_before=48, space_after=0, line_spacing=1.15)


def add_subcover_page(
    doc: Document,
    *,
    author: str,
    title: str,
    specialty: str,
    code: str,
    supervisors: list[str],
    year: str,
) -> None:
    """4.5.2. Mau trang phu bia luan van."""
    doc.add_page_break()
    add_ministry_header(doc)
    add_p(doc, "HỌC VIỆN QUÂN Y", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_line_indent=0, space_before=4, space_after=36, line_spacing=1.15)
    add_p(doc, author.upper(), align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_line_indent=0, space_before=12, space_after=42, line_spacing=1.3)
    add_p(doc, title.upper(), align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=18, first_line_indent=0, space_before=8, space_after=18, line_spacing=1.35)
    add_p(doc, f"Chuyên ngành: {specialty}", align=WD_ALIGN_PARAGRAPH.CENTER, first_line_indent=0, space_before=6, space_after=4, line_spacing=1.3)
    add_p(doc, f"Mã số: {code}", align=WD_ALIGN_PARAGRAPH.CENTER, first_line_indent=0, space_before=0, space_after=36, line_spacing=1.3)
    add_p(doc, "LUẬN VĂN BÁC SĨ NỘI TRÚ", align=WD_ALIGN_PARAGRAPH.CENTER, first_line_indent=0, space_before=12, space_after=24, line_spacing=1.3)
    add_p(doc, "NGƯỜI HƯỚNG DẪN KHOA HỌC:", align=WD_ALIGN_PARAGRAPH.LEFT, first_line_indent=0, left_indent=6.0, space_before=6, space_after=4, line_spacing=1.3)
    for idx, sup in enumerate(supervisors, start=1):
        label = sup if sup.strip().startswith(f"{idx}.") else f"{idx}. {sup}"
        add_p(doc, label, align=WD_ALIGN_PARAGRAPH.LEFT, first_line_indent=0, left_indent=6.5, space_before=2, space_after=4, line_spacing=1.3)
    add_p(doc, f"HÀ NỘI - {year}", align=WD_ALIGN_PARAGRAPH.CENTER, first_line_indent=0, space_before=64, space_after=0, line_spacing=1.15)


def add_declaration_page(doc: Document, *, author: str, declaration_type: int) -> None:
    """4.5.3. Mau trang Loi cam doan (Mau 1 or Mau 2)."""
    add_p(doc, "LỜI CAM ĐOAN", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_line_indent=0, space_before=12, space_after=18)
    if declaration_type == 1:
        add_p(
            doc,
            "Tôi xin cam đoan đây là công trình nghiên cứu của tôi với sự hướng dẫn khoa học của tập thể cán bộ hướng dẫn.",
            space_after=8,
        )
        add_p(
            doc,
            "Các kết quả nêu trong luận văn là trung thực và được công bố một phần trong các bài báo khoa học. Luận văn chưa từng được công bố. Nếu có điều gì trái tôi xin hoàn toàn chịu trách nhiệm.",
            space_after=24,
        )
        sig_bold = True
        sign_hint = "(ký tên)"
    else:
        add_p(
            doc,
            "Tôi xin cam đoan luận văn này là một phần (hoặc toàn bộ) số liệu trong đề tài (công trình) nghiên cứu có tên: “......”. Kết quả đề tài (công trình) này là thành quả nghiên cứu của tập thể mà tôi là một thành viên chính. Tôi đã được chủ nhiệm đề tài và toàn bộ các thành viên trong nhóm nghiên cứu đồng ý cho phép sử dụng đề tài (công trình) này vào trong luận văn để bảo vệ lấy bằng bác sĩ nội trú. Các số liệu, kết quả nêu trong luận văn là trung thực và chưa từng được ai công bố trong bất cứ công trình nào khác.",
            space_after=24,
        )
        sig_bold = False
        sign_hint = "(Ký tên)"

    tbl = doc.add_table(rows=1, cols=2)
    remove_table_borders(tbl)
    tbl.autofit = False
    tbl.rows[0].cells[0].width = Cm(7.5)
    right_cell = tbl.rows[0].cells[1]
    right_cell.width = Cm(8.0)

    for idx, (text, sa) in enumerate([("Tác giả", 6), (sign_hint, 42), (author, 0)]):
        p = right_cell.paragraphs[0] if idx == 0 else right_cell.add_paragraph()
        p.style = "HVQY_NoiDungBang"
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(sa)
        p.paragraph_format.line_spacing = 1.5
        r = p.add_run(text)
        r.bold = sig_bold


def add_three_col_list_table(
    doc: Document,
    title: str,
    headers: tuple[str, str, str],
    rows_data: list[tuple[str, str, str]],
    col_widths: tuple[float, float, float],
    col_aligns: tuple[WD_ALIGN_PARAGRAPH, WD_ALIGN_PARAGRAPH, WD_ALIGN_PARAGRAPH],
) -> None:
    """Horizontal-bordered 3-column list table matching HVQY pp. 5 & 16 (used for Abbreviations)."""
    doc.add_page_break()
    add_p(doc, title, align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_line_indent=0, space_before=6, space_after=12)
    tbl = doc.add_table(rows=1 + len(rows_data), cols=3)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    remove_table_borders(tbl)
    tbl.autofit = False

    hdr_trpr = tbl.rows[0]._tr.get_or_add_trPr()
    hdr_trpr.append(OxmlElement("w:tblHeader"))
    hdr_trpr.append(OxmlElement("w:cantSplit"))

    for c_idx, text in enumerate(headers):
        cell = tbl.rows[0].cells[c_idx]
        cell.width = Cm(col_widths[c_idx])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_borders(cell, top=("single", 6), bottom=("single", 6), left="none", right="none")
        p = cell.paragraphs[0]
        p.style = "HVQY_NoiDungBang"
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(text)
        r.bold = True

    for r_idx, row_vals in enumerate(rows_data, start=1):
        tbl.rows[r_idx]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        for c_idx, val in enumerate(row_vals):
            cell = tbl.rows[r_idx].cells[c_idx]
            cell.width = Cm(col_widths[c_idx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.style = "HVQY_NoiDungBang"
            p.alignment = col_aligns[c_idx]
            p.add_run(val)


def add_hvqy_toc_page(doc: Document, *, include_flowcharts: bool = True) -> None:
    """4.5.4. Dynamic Word Table of Contents page matching HVQY front-matter order."""
    doc.add_page_break()
    add_p(doc, "MỤC LỤC", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_line_indent=0, space_before=6, space_after=6)
    add_p(doc, "Trang", align=WD_ALIGN_PARAGRAPH.RIGHT, first_line_indent=0, space_before=0, space_after=6, line_spacing=1.2)

    front_items = [
        "Trang phụ bìa",
        "Lời cam đoan",
        "Mục lục",
        "Danh mục các chữ, ký hiệu viết tắt trong luận văn",
        "Danh mục các bảng",
        "Danh mục các biểu đồ",
        "Danh mục các hình",
    ]
    if include_flowcharts:
        front_items.append("Danh mục các sơ đồ")
    for item in front_items:
        add_p(doc, item, align=WD_ALIGN_PARAGRAPH.LEFT, first_line_indent=0, space_before=0, space_after=3, line_spacing=1.3)

    # Live Word TOC field collecting HVQY_PhanChinh (outlineLvl=0) + Heading 1-3
    p_toc = doc.add_paragraph(style="toc 1")
    add_word_field(
        p_toc,
        'TOC \\o "1-3" \\h \\z \\u',
        "[Nhấp chuột phải vào dòng này và chọn Update Field (hoặc nhấn F9) để cập nhật Mục lục tự động]",
    )


def add_hvqy_tof_page(
    doc: Document,
    title: str,
    label: str,
    col_header: Optional[str] = None,
    *,
    col_widths: tuple[float, float, float] = (2.5, 11.0, 2.0),
) -> None:
    """4.5.5. Dynamic Word Table of Figures page (HVQY 2-line header bar + live TOC \\c field)."""
    doc.add_page_break()
    add_p(doc, title, align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_line_indent=0, space_before=6, space_after=10)

    # HVQY 2-horizontal-line header bar (no vertical lines, no bottom data border)
    hdr_lbl = col_header or label
    name_col = f"Tên {label.lower()}"
    tbl = doc.add_table(rows=1, cols=3)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    remove_table_borders(tbl)
    tbl.autofit = False
    for idx, (txt, align) in enumerate(
        [
            (hdr_lbl, WD_ALIGN_PARAGRAPH.LEFT),
            (name_col, WD_ALIGN_PARAGRAPH.CENTER),
            ("Trang", WD_ALIGN_PARAGRAPH.RIGHT),
        ]
    ):
        cell = tbl.rows[0].cells[idx]
        cell.width = Cm(col_widths[idx])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_borders(cell, top=("single", 6), bottom=("single", 6), left="none", right="none")
        p = cell.paragraphs[0]
        p.style = "HVQY_NoiDungBang"
        p.alignment = align
        r = p.add_run(txt)
        r.bold = True

    # Live Word Table of Figures field (uses Table of Figures style, auto-updates via F9)
    p_tof = doc.add_paragraph(style="table of figures")
    p_tof.paragraph_format.space_before = Pt(4)
    add_word_field(
        p_tof,
        f'TOC \\h \\z \\c "{label}"',
        f"[Nhấp chuột phải -> Update Field để cập nhật Danh mục {label.lower()} tự động]",
    )


# ---------------------------------------------------------------------------
# Sample Compliant Table, Figure, Chart, and Editable Word-Shapes Flowchart
# ---------------------------------------------------------------------------

def add_sample_table_and_figure(doc: Document) -> None:
    """Compliant sample Table 1.1 (native SEQ caption above, white background, bold header only,
    tblHeader+cantSplit, HVQY_Nguon below) and Figure 1.1 (native SEQ caption + HVQY_Nguon below)."""
    add_hvqy_caption(
        doc,
        "Bảng",
        "Tên bảng minh họa theo chuẩn Học viện Quân y",
        bookmark_name="_RefBang1_1",
        chapter_fallback=1,
        seq_fallback=1,
    )

    tbl = doc.add_table(rows=3, cols=3)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_grid_table_borders(tbl)
    tbl.autofit = False
    col_widths = [Cm(7.5), Cm(4.0), Cm(4.0)]
    headers = ["Chỉ tiêu", "Số lượng (n)", "Tỷ lệ (%)"]
    rows = [("Nhóm nghiên cứu", "30", "50,0"), ("Nhóm đối chứng", "30", "50,0")]

    hdr_trpr = tbl.rows[0]._tr.get_or_add_trPr()
    hdr_trpr.append(OxmlElement("w:tblHeader"))
    hdr_trpr.append(OxmlElement("w:cantSplit"))

    for c_idx, text in enumerate(headers):
        cell = tbl.rows[0].cells[c_idx]
        cell.width = col_widths[c_idx]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.style = "HVQY_NoiDungBang"
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(text)
        r.bold = True

    for r_idx, rdata in enumerate(rows, start=1):
        tbl.rows[r_idx]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        for c_idx, val in enumerate(rdata):
            cell = tbl.rows[r_idx].cells[c_idx]
            cell.width = col_widths[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.style = "HVQY_NoiDungBang"
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx == 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.add_run(val)

    add_p(doc, "* Nguồn: theo Tác giả A (2024) [1]", style="HVQY_Nguon")

    # Sample Figure 1.1 placeholder
    fig_box = doc.add_table(rows=1, cols=1)
    fig_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_grid_table_borders(fig_box)
    cell = fig_box.rows[0].cells[0]
    cell.width = Cm(12.0)
    p_img = cell.paragraphs[0]
    p_img.style = "HVQY_NoiDungBang"
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(24)
    p_img.paragraph_format.space_after = Pt(24)
    r_img = p_img.add_run("[Chèn ảnh hoặc hình vẽ tại đây]")
    r_img.italic = True

    add_hvqy_caption(
        doc,
        "Hình",
        "Tên hình minh họa đặt phía dưới hình",
        bookmark_name="_RefHinh1_1",
        chapter_fallback=1,
        seq_fallback=1,
    )
    add_p(doc, "* Nguồn: theo Tác giả B (2023) [2]", style="HVQY_Nguon")


def add_editable_sample_flowchart(doc: Document) -> None:
    """Insert a compact black-and-white native Word DrawingML flowchart (editable in Word)."""
    cm_emu = 360000
    ns = (
        'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
        'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup" '
        'xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape"'
    )

    def _box(sid: int, name: str, x: float, y: float, w: float, h: float, lines: list[str]) -> str:
        ps = "".join(
            '<w:p><w:pPr><w:jc w:val="center"/><w:ind w:left="0" w:firstLine="0"/><w:spacing w:before="0" w:after="0" w:line="264" w:lineRule="auto"/></w:pPr>'
            '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="Times New Roman" w:cs="Times New Roman"/>'
            '<w:color w:val="000000"/><w:sz w:val="26"/><w:szCs w:val="26"/></w:rPr>'
            f'<w:t xml:space="preserve">{_xml_escape(ln)}</w:t></w:r></w:p>'
            for ln in lines
        )
        return (
            f'<wps:wsp><wps:cNvPr id="{sid}" name="{_xml_escape(name)}"/><wps:cNvSpPr/>'
            f'<wps:spPr><a:xfrm><a:off x="{int(x * cm_emu)}" y="{int(y * cm_emu)}"/><a:ext cx="{int(w * cm_emu)}" cy="{int(h * cm_emu)}"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            '<a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill>'
            '<a:ln w="9525"><a:solidFill><a:srgbClr val="000000"/></a:solidFill></a:ln></wps:spPr>'
            f'<wps:txbx><w:txbxContent>{ps}</w:txbxContent></wps:txbx>'
            '<wps:bodyPr rot="0" vert="horz" wrap="square" lIns="45720" tIns="27432" rIns="45720" bIns="27432" anchor="ctr" anchorCtr="0"><a:noAutofit/></wps:bodyPr></wps:wsp>'
        )

    def _arr(sid: int, name: str, x1: float, y1: float, x2: float, y2: float) -> str:
        flips = (' flipH="1"' if x2 < x1 else "") + (' flipV="1"' if y2 < y1 else "")
        return (
            f'<wps:wsp><wps:cNvPr id="{sid}" name="{_xml_escape(name)}"/><wps:cNvCnPr/>'
            f'<wps:spPr><a:xfrm{flips}><a:off x="{int(min(x1, x2) * cm_emu)}" y="{int(min(y1, y2) * cm_emu)}"/>'
            f'<a:ext cx="{int(abs(x2 - x1) * cm_emu)}" cy="{int(abs(y2 - y1) * cm_emu)}"/></a:xfrm>'
            '<a:prstGeom prst="line"><a:avLst/></a:prstGeom>'
            '<a:ln w="9525"><a:solidFill><a:srgbClr val="000000"/></a:solidFill><a:tailEnd type="triangle" w="med" len="med"/></a:ln></wps:spPr>'
            '<wps:bodyPr/></wps:wsp>'
        )

    shapes = [
        _box(9101, "Mau_Top", 1.2, 0.2, 7.6, 1.5, ["Đối tượng nghiên cứu", "(n = ...)"]),
        _arr(9102, "Mau_Arr1", 8.8, 0.95, 10.6, 0.95),
        _box(9103, "Mau_MT1", 10.6, 0.45, 3.6, 1.0, ["Mục tiêu 1"]),
        _arr(9104, "Mau_Down1", 5.0, 1.7, 5.0, 3.4),
        _arr(9105, "Mau_ExclArr", 5.0, 2.55, 8.6, 2.55),
        _box(9106, "Mau_Excl", 8.6, 2.05, 5.6, 1.0, ["Tiêu chuẩn loại trừ"]),
        _box(9107, "Mau_Mid", 1.2, 3.4, 7.6, 1.5, ["Nhóm nghiên cứu / Can thiệp", "(n = ...)"]),
        _arr(9108, "Mau_Arr2", 8.8, 4.15, 10.6, 4.15),
        _box(9109, "Mau_MT2", 10.6, 3.65, 3.6, 1.0, ["Mục tiêu 2"]),
        _arr(9110, "Mau_Down2", 5.0, 4.9, 5.0, 6.3),
        _box(9111, "Mau_End", 1.2, 6.3, 7.6, 1.4, ["Đánh giá kết quả và phân tích số liệu"]),
    ]
    w_emu, h_emu = int(14.8 * cm_emu), int(8.0 * cm_emu)
    xml = (
        f'<w:drawing {ns}><wp:inline distT="0" distB="0" distL="0" distR="0">'
        f'<wp:extent cx="{w_emu}" cy="{h_emu}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
        '<wp:docPr id="9001" name="SoDoNghienCuu_Mau"/><wp:cNvGraphicFramePr/>'
        '<a:graphic><a:graphicData uri="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup">'
        f'<wpg:wgp><wpg:cNvGrpSpPr/><wpg:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{w_emu}" cy="{h_emu}"/>'
        f'<a:chOff x="0" y="0"/><a:chExt cx="{w_emu}" cy="{h_emu}"/></a:xfrm></wpg:grpSpPr>'
        f'{"".join(shapes)}</wpg:wgp></a:graphicData></a:graphic></wp:inline></w:drawing>'
    )
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    p.add_run()._r.append(parse_xml(xml))

    add_hvqy_caption(
        doc,
        "Sơ đồ",
        "Sơ đồ nghiên cứu",
        bookmark_name="_RefSoDo2_1",
        chapter_fallback=2,
        seq_fallback=1,
    )


def add_sample_chart_placeholder(doc: Document) -> None:
    """Insert a sample Biểu đồ placeholder with native SEQ caption in Chapter 3."""
    chart_box = doc.add_table(rows=1, cols=1)
    chart_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_grid_table_borders(chart_box)
    cell = chart_box.rows[0].cells[0]
    cell.width = Cm(12.0)
    p_c = cell.paragraphs[0]
    p_c.style = "HVQY_NoiDungBang"
    p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c.paragraph_format.space_before = Pt(20)
    p_c.paragraph_format.space_after = Pt(20)
    r_c = p_c.add_run("[Chèn biểu đồ kết quả nghiên cứu tại đây]")
    r_c.italic = True

    add_hvqy_caption(
        doc,
        "Biểu đồ",
        "Tên biểu đồ minh họa kết quả nghiên cứu",
        bookmark_name="_RefBieuDo3_1",
        chapter_fallback=3,
        seq_fallback=1,
    )


def add_main_body(doc: Document, option: int) -> None:
    """Populate main sections using pure HVQY Word Styles, Multilevel Headings, and live Cross-references."""
    add_p(doc, "ĐẶT VẤN ĐỀ", style="HVQY_PhanChinh")
    add_p(
        doc,
        "Trình bày tính cấp thiết của đề tài, khoảng trống nghiên cứu và mục tiêu nghiên cứu (khuyến nghị 2–3 trang; được phép trích dẫn tài liệu tham khảo theo dạng\u00A0[1],\u00A0[2]; tránh dùng chữ viết tắt trong phần Đặt vấn đề và không viết tắt trong Mục tiêu nghiên cứu).",
    )

    doc.add_page_break()
    add_p(doc, "TỔNG QUAN TÀI LIỆU", style="Heading 1")
    add_p(doc, "Tiểu mục cấp hai minh họa cấu trúc đánh số tự động", style="Heading 2")
    p_ch1 = doc.add_paragraph()
    p_ch1.add_run(
        "Nội dung Chương 1 khuyến nghị 15–20 trang. Trích dẫn nhiều tài liệu đặt độc lập từng ngoặc vuông tăng dần, cách nhau bằng dấu phẩy và khoảng trắng, ví dụ\u00A0[1],\u00A0[2]. "
        "Khi bắt đầu viết tắt ở nội dung chính, luôn giải nghĩa đầy đủ ở lần xuất hiện đầu tiên như bệnh nhân (BN) hay Tổ chức Y tế thế giới (WHO), chỉ viết tắt các cụm từ lặp lại ít nhất ba lần và đối khớp hai chiều với danh mục viết tắt. "
        "Số liệu minh họa được trình bày tại ("
    )
    add_hvqy_cross_ref(p_ch1, "_RefBang1_1", "Bảng 1.1")
    p_ch1.add_run(") và hình vẽ minh họa tại (")
    add_hvqy_cross_ref(p_ch1, "_RefHinh1_1", "Hình 1.1")
    p_ch1.add_run(").")

    add_p(doc, "Tiểu mục cấp ba minh họa in đậm nghiêng", style="Heading 3")
    add_p(doc, "Tiểu mục cấp bốn là cấp sâu nhất theo quy định", style="Heading 4")
    add_p(
        doc,
        "- Sử dụng style HVQY_GachDauDong cho các gạch đầu dòng, giữ chữ đứng in thường đồng nhất và không in đậm cụm từ dẫn đầu dòng.",
        style="HVQY_GachDauDong",
    )
    add_p(
        doc,
        "- Khuyến nghị theo dõi sát diễn biến lâm sàng của BN theo tiêu chuẩn của WHO trước khi đưa vào phân tích.",
        style="HVQY_GachDauDong",
    )
    add_sample_table_and_figure(doc)

    doc.add_page_break()
    add_p(doc, "ĐỐI TƯỢNG VÀ PHƯƠNG PHÁP NGHIÊN CỨU", style="Heading 1")
    add_p(doc, "Đối tượng nghiên cứu", style="Heading 2")
    add_p(
        doc,
        "Khuyến nghị Chương 2 từ 10–15 trang. Trình bày tiêu chuẩn lựa chọn BN, tiêu chuẩn loại trừ, cỡ mẫu (sử dụng Word Equation gốc như phương trình (2.1)), địa điểm và thời gian nghiên cứu.",
    )
    add_hvqy_equation(
        doc,
        omml_run("n")
        + omml_run(" = ", normal=True)
        + omml_frac(
            omml_sub_sup(omml_run("Z"), omml_run("1−α/2"), omml_run("2", normal=True))
            + omml_run(" · ", normal=True)
            + omml_run("p")
            + omml_delim(omml_run("1", normal=True) + omml_run(" − ", normal=True) + omml_run("p")),
            omml_sup(omml_run("d"), omml_run("2", normal=True)),
        ),
        eq_number="(2.1)",
    )
    add_p(doc, "Phương pháp nghiên cứu", style="Heading 2")
    p_ch2 = doc.add_paragraph()
    p_ch2.add_run(
        "Trình bày thiết kế nghiên cứu, quy trình can thiệp, biến số, xử lý thống kê và đạo đức nghiên cứu theo hướng dẫn của WHO; tiến trình thu tuyển BN được tóm tắt tại ("
    )
    add_hvqy_cross_ref(p_ch2, "_RefSoDo2_1", "Sơ đồ 2.1")
    p_ch2.add_run(").")
    add_editable_sample_flowchart(doc)

    if option == 1:
        doc.add_page_break()
        add_p(doc, "KẾT QUẢ NGHIÊN CỨU", style="Heading 1")
        add_p(doc, "Đặc điểm chung của đối tượng nghiên cứu", style="Heading 2")
        p_ch3 = doc.add_paragraph()
        p_ch3.add_run(
            "Khuyến nghị Chương 3 từ 20–25 trang. Lưu ý bắt buộc: KHÔNG sử dụng trích dẫn tài liệu tham khảo trong phần Kết quả nghiên cứu. Biểu đồ minh họa kết quả trên nhóm BN trình bày ở ("
        )
        add_hvqy_cross_ref(p_ch3, "_RefBieuDo3_1", "Biểu đồ 3.1")
        p_ch3.add_run(").")
        add_sample_chart_placeholder(doc)

        doc.add_page_break()
        add_p(doc, "BÀN LUẬN", style="Heading 1")
        add_p(doc, "Bàn luận về đặc điểm đối tượng nghiên cứu", style="Heading 2")
        p_ch4 = doc.add_paragraph()
        p_ch4.add_run(
            "Khuyến nghị Chương 4 từ 15–20 trang. Khi dẫn chiếu ngược lại số liệu đã trình bày ở các chương trước như phân bố nhóm nghiên cứu ("
        )
        add_hvqy_cross_ref(p_ch4, "_RefBang1_1", "Bảng 1.1")
        p_ch4.add_run("), tiến trình thu tuyển (")
        add_hvqy_cross_ref(p_ch4, "_RefSoDo2_1", "Sơ đồ 2.1")
        p_ch4.add_run(") hay kết quả theo dõi (")
        add_hvqy_cross_ref(p_ch4, "_RefBieuDo3_1", "Biểu đồ 3.1")
        p_ch4.add_run(
            ") để đối chiếu với các tác giả trong và ngoài nước và khuyến cáo của WHO\u00A0[1],\u00A0[2], bắt buộc dùng liên kết chéo tự động để số bảng, biểu đồ và sơ đồ luôn cập nhật đồng bộ."
        )
    else:
        doc.add_page_break()
        add_p(doc, "KẾT QUẢ NGHIÊN CỨU VÀ BÀN LUẬN", style="Heading 1")
        add_p(doc, "Đặc điểm chung của đối tượng nghiên cứu", style="Heading 2")
        p_ch3 = doc.add_paragraph()
        p_ch3.add_run(
            "Khuyến nghị Chương 3 từ 30–40 trang (Phương án 2). Số liệu tự nghiên cứu của BN không gắn tài liệu tham khảo; chỉ trích dẫn tài liệu tham khảo ở nội dung bàn luận, đối chiếu với WHO\u00A0[1],\u00A0[2]. Biểu đồ minh họa trình bày tại ("
        )
        add_hvqy_cross_ref(p_ch3, "_RefBieuDo3_1", "Biểu đồ 3.1")
        p_ch3.add_run(") và liên kết ngược lại bảng đối chiếu (")
        add_hvqy_cross_ref(p_ch3, "_RefBang1_1", "Bảng 1.1")
        p_ch3.add_run(").")
        add_sample_chart_placeholder(doc)

    doc.add_page_break()
    add_p(doc, "KẾT LUẬN", style="HVQY_PhanChinh")
    add_p(
        doc,
        "Khuyến nghị 1–3 trang, bám sát các mục tiêu nghiên cứu. Lưu ý bắt buộc: không sử dụng tài liệu tham khảo và không viết tắt trong phần Kết luận.",
    )

    doc.add_page_break()
    add_p(doc, "KIẾN NGHỊ", style="HVQY_PhanChinh")
    add_p(
        doc,
        "Kiến nghị về việc ứng dụng hoặc nghiên cứu tiếp theo. Lưu ý bắt buộc: không sử dụng tài liệu tham khảo và không viết tắt trong phần Kiến nghị.",
    )

    doc.add_page_break()
    add_p(doc, "TÀI LIỆU THAM KHẢO", style="HVQY_PhanChinh")
    add_p(
        doc,
        "[Sắp xếp theo thứ tự xuất hiện trong luận văn, không phân biệt ngôn ngữ; không ghi học hàm, học vị, cấp bậc, chức vụ; xóa hai dòng mẫu dưới đây và thay bằng danh mục thật.]",
        italic=True,
        size=12,
        first_line_indent=0,
        space_after=8,
    )

    p_ref1 = doc.add_paragraph(style="HVQY_TLTK")
    for txt, it in [
        ("1. Hamill O.P., Marty A., Neher E., et al. (1981) Improved patch-clamp techniques for high-resolution current recordings from cells and cell free membrane patches. ", False),
        ("Pflugers Arch.", True),
        (", 391:85-100.", False),
    ]:
        r = p_ref1.add_run(txt)
        if it:
            r.italic = True

    p_ref2 = doc.add_paragraph(style="HVQY_TLTK")
    for txt, it in [
        ("2. Bộ Giáo dục và Đào tạo (2002) ", False),
        ("Các văn bản pháp luật về đào tạo sau đại học", True),
        (", Nhà xuất bản Giáo dục, Hà Nội.", False),
    ]:
        r = p_ref2.add_run(txt)
        if it:
            r.italic = True

    doc.add_page_break()
    add_p(doc, "PHỤ LỤC", style="HVQY_PhanChinh")
    add_p(doc, "Phụ lục 1. Mẫu bệnh án nghiên cứu / Danh sách người bệnh / Công cụ thu thập số liệu.")


def add_spine_section(doc: Document, *, author: str, year: str) -> None:
    """Append a dedicated vertical spine template page matching page 12 of HVQY regulation."""
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_a4_margins(sec)
    set_page_border(sec, False)
    clear_header_footer(sec)

    add_p(doc, "MẪU GÁY LUẬN VĂN (IN NHŨ VÀNG KHI ĐÓNG BÌA CỨNG NỘP THƯ VIỆN)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_line_indent=0, space_after=12)

    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_grid_table_borders(tbl)
    tbl.autofit = False
    cell = tbl.rows[0].cells[0]
    cell.width = Cm(2.2)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

    tr_pr = tbl.rows[0]._tr.get_or_add_trPr()
    tr_height = OxmlElement("w:trHeight")
    tr_height.set(qn("w:val"), str(int(22.0 * 567)))
    tr_height.set(qn("w:hRule"), "exact")
    tr_pr.append(tr_height)

    tc_pr = cell._tc.get_or_add_tcPr()
    text_dir = OxmlElement("w:textDirection")
    text_dir.set(qn("w:val"), "tbRl")
    tc_pr.append(text_dir)

    p = cell.paragraphs[0]
    p.style = "HVQY_NoiDungBang"
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(f"{author.upper()}          LUẬN VĂN BÁC SĨ NỘI TRÚ -          HÀ NỘI {year}")
    r.bold = True


def build_template(
    *,
    output: Path,
    option: int,
    author: str,
    title: str,
    specialty: str,
    code: str,
    supervisors: list[str],
    year: str,
    declaration: int,
    include_spine: bool,
) -> Path:
    doc = Document()
    configure_document_styles(doc, chapter_start=1, enable_update_fields=True)

    # Section 1: Framed Cover & Sub-cover (no page numbers)
    sec1 = doc.sections[0]
    configure_a4_margins(sec1)
    set_page_border(sec1, True)
    clear_header_footer(sec1)
    add_cover_page(doc, author=author, title=title, year=year)
    add_subcover_page(
        doc,
        author=author,
        title=title,
        specialty=specialty,
        code=code,
        supervisors=supervisors,
        year=year,
    )

    # Section 2: Front matter (no page border, no page numbers)
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_a4_margins(sec2)
    set_page_border(sec2, False)
    clear_header_footer(sec2)
    add_declaration_page(doc, author=author, declaration_type=declaration)
    add_hvqy_toc_page(doc, include_flowcharts=True)
    add_three_col_list_table(
        doc,
        "DANH MỤC CÁC CHỮ, KÝ HIỆU VIẾT TẮT TRONG LUẬN VĂN",
        ("TT", "Phần viết tắt", "Phần viết đầy đủ"),
        [
            ("1", "BN", "Bệnh nhân"),
            ("2", "WHO", "World Health Organization (Tổ chức Y tế thế giới)"),
        ],
        (1.8, 4.2, 9.5),
        (WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT),
    )
    add_hvqy_tof_page(doc, "DANH MỤC CÁC BẢNG", "Bảng")
    add_hvqy_tof_page(doc, "DANH MỤC CÁC BIỂU ĐỒ", "Biểu đồ")
    add_hvqy_tof_page(doc, "DANH MỤC CÁC HÌNH", "Hình")
    add_hvqy_tof_page(doc, "DANH MỤC CÁC SƠ ĐỒ", "Sơ đồ")

    # Section 3: Main Body + References + Appendix (top-center Arabic page numbers starting at 1)
    sec3 = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_a4_margins(sec3)
    set_page_border(sec3, False)
    clear_header_footer(sec3)
    add_top_center_page_number(sec3)
    set_page_number_start(sec3, 1)
    add_main_body(doc, option=option)

    if include_spine:
        add_spine_section(doc, author=author, year=year)

    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output))
    return output


def parse_args(argv: Optional[Iterable[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Tạo tệp mẫu Luận văn Bác sĩ Nội trú chuẩn Học viện Quân y (Phụ lục V - 2016)."
    )
    parser.add_argument("--output", "-o", required=True, help="Đường dẫn tệp .docx đầu ra")
    parser.add_argument("--option", type=int, choices=(1, 2), default=1, help="Phương án bố cục: 1 (4 chương) hoặc 2 (3 chương gộp KQ&BL)")
    parser.add_argument("--author", default="HỌ VÀ TÊN TÁC GIẢ LUẬN VĂN", help="Họ và tên tác giả luận văn")
    parser.add_argument("--title", default="TÊN ĐỀ TÀI LUẬN VĂN", help="Tên đề tài luận văn")
    parser.add_argument("--specialty", default="........................................", help="Tên chuyên ngành")
    parser.add_argument("--code", default="...........................", help="Mã số chuyên ngành")
    parser.add_argument("--supervisors", nargs="+", default=["........................................", "........................................"], help="Danh sách người hướng dẫn khoa học")
    parser.add_argument("--year", default="20...", help="Năm bảo vệ (ví dụ: 2026)")
    parser.add_argument("--declaration", type=int, choices=(1, 2), default=1, help="Mẫu Lời cam đoan: 1 (độc lập) hoặc 2 (đề tài tập thể)")
    parser.add_argument("--include-spine", action="store_true", help="Thêm trang Mẫu gáy luận văn ở cuối tệp")
    return parser.parse_args(argv)


def main(argv: Optional[Iterable[str]] = None) -> int:
    args = parse_args(argv)
    out = build_template(
        output=Path(args.output),
        option=args.option,
        author=args.author,
        title=args.title,
        specialty=args.specialty,
        code=args.code,
        supervisors=args.supervisors,
        year=args.year,
        declaration=args.declaration,
        include_spine=args.include_spine,
    )
    print(f"Đã tạo tệp mẫu luận văn HVQY BSNT (Phương án {args.option}, Lời cam đoan mẫu {args.declaration}): {out.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
