#!/usr/bin/env python3
"""Audit a Microsoft Word (.docx) thesis (and optional exported .pdf) against
HVQY BSNT Formatting Regulation (Phu luc V, Decision dated 08/8/2016), including:
- Page setup (A4, margins 3.0/3.0/3.5/2.0 cm, top-center page numbers)
- Word Styles & Theme lock (Zero Theme Drift, 15-style HVQY system, no Calibri/blue defaults)
- Typography, line spacing, prose inline-bold detection, subsection depth (<= 4 digits)
- Captions (STYLEREF + SEQ native fields, Table/Figure placement, Table of Figures automation)
- Tables (pure white background, bold header only, TNR 12-14pt, tblHeader, front-matter borders)
- Abbreviations (prohibited zones, >= 3 occurrence threshold, first-use expansion, 1-to-1 sync, ABC order)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Optional

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"

# Standard non-abbreviation uppercase tokens excluded from abbreviation audits
ABBR_WHITELIST = {
    "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
    "A", "B", "C", "D", "E", "F", "G", "H", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "U", "W", "Y", "Z",
    "A4", "A3", "UI", "IU", "SI", "PH", "CM", "MM", "ML", "MG", "KG", "HZ", "SD", "SE", "IQR", "CI", "OR", "RR", "HR",
    "QD", "TT", "ND", "CP", "BYT", "HVQY", "BSNT", "BSCK", "CKI", "CKII", "BS", "TS", "PGS", "GS", "THS",
    "BV", "TP", "HCM", "VN", "PDF", "DOCX", "SPSS", "STATA", "SAS", "EXCEL", "WORD", "ABC",
    "TLTK", "KHONG", "TT-BYT", "QĐ-BYT", "QĐ-HVQY", "NĐ-CP",
    "A1", "A12", "C1", "B1", "B2", "T1", "T2", "L1", "L2", "C2", "C3",
}


@dataclass
class Finding:
    severity: str  # ERROR | WARNING | INFO
    rule: str
    message: str
    location: str = ""


def norm_key(text: str) -> str:
    """Normalize Vietnamese text for robust heading/keyword matching."""
    text = text.replace("Đ", "D").replace("đ", "d")
    decomposed = unicodedata.normalize("NFD", text)
    stripped = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    return re.sub(r"\s+", " ", stripped).strip().lower()


def emu_to_cm(emu: Optional[int]) -> Optional[float]:
    if emu is None:
        return None
    return round(emu / 360000.0, 2)


def get_doc_defaults(doc: Document) -> dict:
    """Read w:docDefaults font name, size (pt), and line spacing."""
    defaults = {"font": None, "size_pt": None, "line_spacing": None, "theme_attrs": []}
    styles_el = doc.styles.element
    doc_defaults = styles_el.find(qn("w:docDefaults"))
    if doc_defaults is None:
        return defaults

    rpr_def = doc_defaults.find(qn("w:rPrDefault"))
    if rpr_def is not None:
        rpr = rpr_def.find(qn("w:rPr"))
        if rpr is not None:
            rfonts = rpr.find(qn("w:rFonts"))
            if rfonts is not None:
                defaults["font"] = rfonts.get(qn("w:ascii")) or rfonts.get(qn("w:hAnsi"))
                for a in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
                    v = rfonts.get(qn(f"w:{a}"))
                    if v:
                        defaults["theme_attrs"].append(f"{a}={v}")
            sz = rpr.find(qn("w:sz"))
            if sz is not None and sz.get(qn("w:val")):
                defaults["size_pt"] = int(sz.get(qn("w:val"))) / 2.0

    ppr_def = doc_defaults.find(qn("w:pPrDefault"))
    if ppr_def is not None:
        ppr = ppr_def.find(qn("w:pPr"))
        if ppr is not None:
            spacing = ppr.find(qn("w:spacing"))
            if spacing is not None:
                line = spacing.get(qn("w:line"))
                line_rule = spacing.get(qn("w:lineRule"))
                if line and (line_rule in (None, "auto")):
                    defaults["line_spacing"] = round(int(line) / 240.0, 2)
    return defaults


def resolve_style_chain(style, defaults: dict) -> dict:
    """Resolve effective font, size_pt, bold, italic, keep_with_next, line_spacing along a Word style chain."""
    font = None
    size_pt = None
    line_spacing = None
    bold = None
    italic = None
    keep_with_next = None
    cur = style
    seen = set()
    while cur is not None and id(cur) not in seen:
        seen.add(id(cur))
        if cur.font:
            if font is None and cur.font.name:
                font = cur.font.name
            if size_pt is None and cur.font.size is not None:
                size_pt = round(cur.font.size.pt, 1)
            if bold is None and cur.font.bold is not None:
                bold = bool(cur.font.bold)
            if italic is None and cur.font.italic is not None:
                italic = bool(cur.font.italic)
        if cur.paragraph_format:
            if keep_with_next is None and cur.paragraph_format.keep_with_next is not None:
                keep_with_next = bool(cur.paragraph_format.keep_with_next)
            if line_spacing is None:
                ls = cur.paragraph_format.line_spacing
                lsr = cur.paragraph_format.line_spacing_rule
                if isinstance(ls, (int, float)) and lsr in (
                    None,
                    WD_LINE_SPACING.SINGLE,
                    WD_LINE_SPACING.ONE_POINT_FIVE,
                    WD_LINE_SPACING.DOUBLE,
                    WD_LINE_SPACING.MULTIPLE,
                ):
                    line_spacing = round(float(ls), 2)
                elif lsr == WD_LINE_SPACING.ONE_POINT_FIVE:
                    line_spacing = 1.5
                elif lsr == WD_LINE_SPACING.SINGLE:
                    line_spacing = 1.0
                elif lsr == WD_LINE_SPACING.DOUBLE:
                    line_spacing = 2.0
        cur = getattr(cur, "base_style", None)

    return {
        "font": font or defaults["font"],
        "size_pt": size_pt if size_pt is not None else defaults["size_pt"],
        "line_spacing": line_spacing if line_spacing is not None else defaults["line_spacing"],
        "bold": bool(bold) if bold is not None else False,
        "italic": bool(italic) if italic is not None else False,
        "keep_with_next": bool(keep_with_next) if keep_with_next is not None else False,
    }


def paragraph_has_page_field(p) -> bool:
    xml = p._p.xml
    if re.search(r"<w:instrText[^>]*>[^<]*\bPAGE\b[^<]*</w:instrText>", xml, re.IGNORECASE):
        return True
    if re.search(r'w:fldSimple[^>]*w:instr="[^"]*\bPAGE\b', xml, re.IGNORECASE):
        return True
    return False


def paragraph_has_seq_field(p) -> bool:
    xml = p._p.xml
    return bool(re.search(r"<w:instrText[^>]*>[^<]*\bSEQ\b", xml, re.IGNORECASE)) or bool(
        re.search(r'w:fldSimple[^>]*w:instr="[^"]*\bSEQ\b', xml, re.IGNORECASE)
    )


def effective_alignment(p) -> Optional[WD_ALIGN_PARAGRAPH]:
    if p.alignment is not None:
        return p.alignment
    cur = p.style
    seen = set()
    while cur is not None and id(cur) not in seen:
        seen.add(id(cur))
        if cur.paragraph_format and cur.paragraph_format.alignment is not None:
            return cur.paragraph_format.alignment
        cur = getattr(cur, "base_style", None)
    return None


def get_heading1_multilevel_start(doc: Document) -> Optional[int]:
    """Return the starting chapter number if Heading1 is bound to a Multilevel List, else None."""
    styles_el = doc.styles.element
    h1 = styles_el.find("w:style[@w:styleId='Heading1']", {"w": W_NS})
    if h1 is None:
        return None
    ppr = h1.find(qn("w:pPr"))
    if ppr is None:
        return None
    num_pr = ppr.find(qn("w:numPr"))
    if num_pr is None:
        return None
    num_id_el = num_pr.find(qn("w:numId"))
    if num_id_el is None or not num_id_el.get(qn("w:val")):
        return None
    num_id = num_id_el.get(qn("w:val"))
    try:
        num_root = doc.part.numbering_part.numbering_definitions._numbering
    except Exception:
        return 1
    num_el = num_root.find(f"w:num[@w:numId='{num_id}']", {"w": W_NS})
    if num_el is None:
        return 1
    abs_ref = num_el.find(qn("w:abstractNumId"))
    if abs_ref is None:
        return 1
    abs_id = abs_ref.get(qn("w:val"))
    abs_el = num_root.find(f"w:abstractNum[@w:abstractNumId='{abs_id}']", {"w": W_NS})
    if abs_el is None:
        return 1
    lvl0 = abs_el.find("w:lvl[@w:ilvl='0']", {"w": W_NS})
    if lvl0 is not None:
        st = lvl0.find(qn("w:start"))
        if st is not None and st.get(qn("w:val")):
            return int(st.get(qn("w:val")))
    return 1


def inspect_styles_and_theme(doc: Document, findings: list[Finding]) -> dict:
    """Audit theme1.xml, docDefaults, and key Word styles for Zero Theme Drift & HVQY spec."""
    defaults = get_doc_defaults(doc)
    theme_non_tnr: list[str] = []
    style_theme_leaks: list[str] = []
    style_mismatch_issues: list[str] = []

    # 1. Check word/theme/theme1.xml Latin fonts
    for part in doc.part.package.parts:
        if str(part.partname).endswith("theme1.xml"):
            xml_str = part.blob.decode("utf-8", errors="replace")
            for grp in ("majorFont", "minorFont"):
                m = re.search(rf"<a:{grp}>(.*?)</a:{grp}>", xml_str, re.S)
                if m:
                    ml = re.search(r'<a:latin\s+typeface="([^"]+)"', m.group(1))
                    if ml and ml.group(1).lower() != "times new roman":
                        theme_non_tnr.append(f"{grp}={ml.group(1)}")
    if theme_non_tnr:
        findings.append(
            Finding(
                "WARNING",
                "4.1 Theme & Styles",
                f"word/theme/theme1.xml vẫn giữ font Office cũ ({', '.join(theme_non_tnr)}); nên khóa về Times New Roman để thanh Styles không lệch với văn bản.",
                "word/theme/theme1.xml",
            )
        )

    # 2. Check docDefaults
    if defaults["theme_attrs"] or (defaults["font"] and defaults["font"].lower() != "times new roman"):
        findings.append(
            Finding(
                "WARNING",
                "4.1 Style mặc định",
                f"w:docDefaults chưa chuẩn Times New Roman (font={defaults['font']}, theme={defaults['theme_attrs']}).",
                "word/styles.xml",
            )
        )
    if defaults["size_pt"] is not None and abs(defaults["size_pt"] - 14.0) > 0.1:
        findings.append(
            Finding(
                "INFO",
                "4.1 Style mặc định",
                f"w:docDefaults đang để cỡ {defaults['size_pt']} pt (khuyến nghị cài 14 pt đồng bộ chuẩn HVQY).",
                "word/styles.xml",
            )
        )

    # 3. Check core styles for *Theme leakage, old colors/sizes, and autoRedefine on TOC
    styles_el = doc.styles.element
    key_style_ids = [
        "Normal", "Heading1", "Heading2", "Heading3", "Heading4",
        "Heading1Char", "Heading2Char", "Heading3Char", "Heading4Char",
        "Caption", "TOC1", "TOC2", "TOC3", "TableofFigures", "Header",
    ]
    present_styles = set()
    for sid in key_style_ids:
        st = styles_el.find(f"w:style[@w:styleId='{sid}']", {"w": W_NS})
        if st is None:
            continue
        present_styles.add(sid)
        rpr = st.find(qn("w:rPr"))
        if rpr is not None:
            rf = rpr.find(qn("w:rFonts"))
            if rf is not None:
                leaks = [a for a in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme") if rf.get(qn(f"w:{a}"))]
                if leaks:
                    style_theme_leaks.append(f"{sid}({','.join(leaks)})")
                else:
                    asc = rf.get(qn("w:ascii"))
                    if asc and asc.lower() != "times new roman":
                        style_mismatch_issues.append(f"{sid} dùng font '{asc}'")
            col = rpr.find(qn("w:color"))
            if col is not None:
                cval = (col.get(qn("w:val")) or "").upper()
                if col.get(qn("w:themeColor")) or (cval and cval not in ("000000", "AUTO")):
                    style_mismatch_issues.append(f"{sid} có màu #{cval or col.get(qn('w:themeColor'))} (yêu cầu đen #000000)")
            sz = rpr.find(qn("w:sz"))
            if sz is not None and sz.get(qn("w:val")):
                sz_pt = int(sz.get(qn("w:val"))) / 2.0
                if abs(sz_pt - 14.0) > 0.1:
                    style_mismatch_issues.append(f"{sid} cỡ {sz_pt} pt (yêu cầu 14 pt)")
        if sid in ("TOC1", "TOC2", "TOC3", "TableofFigures") and st.find(qn("w:autoRedefine")) is not None:
            style_mismatch_issues.append(f"{sid} đang bật autoRedefine (Word dễ tự đổi lại cỡ 12 pt)")

    if style_theme_leaks:
        findings.append(
            Finding(
                "ERROR",
                "4.1 Lệch Style và Văn bản",
                f"Phát hiện thuộc tính font Theme cũ còn sót trên Style: {', '.join(style_theme_leaks[:8])}. Điều này làm thanh Styles Ribbon hiển thị font cũ (Calibri) lệch với văn bản Times New Roman.",
                "word/styles.xml",
            )
        )
    if style_mismatch_issues:
        findings.append(
            Finding(
                "WARNING",
                "4.1 Chuẩn hóa Word Styles",
                "Một số Style chưa khớp chuẩn HVQY (Times New Roman 14 pt, màu đen): " + "; ".join(style_mismatch_issues[:6]) + ".",
                "word/styles.xml",
            )
        )
    if "TableofFigures" not in present_styles:
        findings.append(
            Finding(
                "INFO",
                "4.5.5 Style Table of Figures",
                "Tệp chưa khai báo style 'Table of Figures' trong styles.xml để đồng bộ Danh mục bảng/biểu đồ/hình/sơ đồ tự động.",
                "word/styles.xml",
            )
        )

    # Check HVQY_GachDauDong indentation (should be Left=0, First-line=1.0 cm, not wide hanging indent)
    gdd = styles_el.find("w:style[@w:styleId='HVQY_GachDauDong']", {"w": W_NS})
    if gdd is not None:
        gppr = gdd.find(qn("w:pPr"))
        if gppr is not None:
            gind = gppr.find(qn("w:ind"))
            if gind is not None:
                left_tw = int(gind.get(qn("w:left")) or "0")
                if left_tw > 400:
                    findings.append(
                        Finding(
                            "WARNING",
                            "4.1 Thụt đầu dòng gạch đầu dòng",
                            f"Style 'HVQY_GachDauDong' đang thụt lề trái {round(left_tw / 567.0, 2)} cm (hanging); nên đặt Left = 0 cm, First-line = 1,0 cm để dòng 2 trở đi thẳng lề trái với văn bản.",
                            "word/styles.xml",
                        )
                    )

    # Check widowControl on Normal (in OOXML default is ON when omitted; only flag if explicitly disabled)
    norm_st = styles_el.find("w:style[@w:styleId='Normal']", {"w": W_NS})
    if norm_st is not None:
        nppr = norm_st.find(qn("w:pPr"))
        wc = nppr.find(qn("w:widowControl")) if nppr is not None else None
        if wc is not None and (wc.get(qn("w:val")) or "").lower() in ("0", "false"):
            findings.append(
                Finding(
                    "INFO",
                    "4.1 Chống dòng mồ côi",
                    "Style 'Normal' đang tắt thuộc tính widowControl (chống rớt 1 dòng lẻ ở đầu/cuối trang).",
                    "word/styles.xml",
                )
            )

    h1_multilevel = get_heading1_multilevel_start(doc) is not None
    return {
        "theme_non_tnr": theme_non_tnr,
        "style_theme_leaks": style_theme_leaks,
        "style_mismatch_count": len(style_mismatch_issues),
        "table_of_figures_style_present": "TableofFigures" in present_styles,
        "heading1_multilevel_bound": h1_multilevel,
    }


def inspect_sections(doc: Document, findings: list[Finding]) -> dict:
    section_summaries = []
    any_header_page_num = False
    any_footer_page_num = False

    for idx, sec in enumerate(doc.sections, start=1):
        w = emu_to_cm(sec.page_width)
        h = emu_to_cm(sec.page_height)
        top = emu_to_cm(sec.top_margin)
        bottom = emu_to_cm(sec.bottom_margin)
        left = emu_to_cm(sec.left_margin)
        right = emu_to_cm(sec.right_margin)

        is_a4_portrait = w is not None and h is not None and abs(w - 21.0) <= 0.25 and abs(h - 29.7) <= 0.25
        is_a4_landscape = w is not None and h is not None and abs(w - 29.7) <= 0.25 and abs(h - 21.0) <= 0.25
        if not is_a4_portrait:
            if is_a4_landscape:
                findings.append(Finding("INFO", "4.1 Khổ giấy", f"Section {idx} đang ở khổ A4 ngang ({w} × {h} cm).", f"Section {idx}"))
            else:
                findings.append(Finding("ERROR", "4.1 Khổ giấy", f"Section {idx} không đúng khổ A4 (hiện tại {w} × {h} cm, quy định 21,0 × 29,7 cm).", f"Section {idx}"))

        expected_margins = [("Lề trên", top, 3.0), ("Lề dưới", bottom, 3.0), ("Lề trái", left, 3.5), ("Lề phải", right, 2.0)]
        margin_issues = []
        for label, actual, exp in expected_margins:
            if actual is None or abs(actual - exp) > 0.08:
                margin_issues.append(f"{label}={actual} cm (yêu cầu {exp:.1f} cm)")
        if margin_issues:
            findings.append(Finding("ERROR", "4.1 Lề trang", f"Section {idx} sai lề: " + "; ".join(margin_issues), f"Section {idx}"))

        header_pnum = []
        footer_pnum = []
        for p in sec.header.paragraphs:
            if paragraph_has_page_field(p):
                header_pnum.append(effective_alignment(p))
        for p in sec.footer.paragraphs:
            if paragraph_has_page_field(p):
                footer_pnum.append(effective_alignment(p))

        if header_pnum:
            any_header_page_num = True
            for al in header_pnum:
                if al != WD_ALIGN_PARAGRAPH.CENTER:
                    findings.append(
                        Finding(
                            "ERROR",
                            "4.1 Số trang",
                            f"Section {idx} đánh số trang ở đầu trang nhưng không căn giữa (alignment={al}).",
                            f"Section {idx} Header",
                        )
                    )
        if footer_pnum:
            any_footer_page_num = True
            findings.append(
                Finding(
                    "ERROR",
                    "4.1 Số trang",
                    f"Section {idx} đang đặt số trang ở cuối trang (Footer); quy định HVQY yêu cầu đặt ở giữa, phía trên đầu mỗi trang (Header).",
                    f"Section {idx} Footer",
                )
            )

        section_summaries.append(
            {
                "section": idx,
                "size_cm": [w, h],
                "margins_cm": {"top": top, "bottom": bottom, "left": left, "right": right},
                "header_page_number": bool(header_pnum),
                "footer_page_number": bool(footer_pnum),
            }
        )

    if not any_header_page_num and not any_footer_page_num:
        findings.append(Finding("ERROR", "4.1 Số trang", "Không tìm thấy trường đánh số trang (PAGE field) trong toàn bộ tài liệu.", "Header/Footer"))

    return {"sections": section_summaries}


def is_toc_paragraph(p, text: str) -> bool:
    """Detect Word TOC / Table of Figures paragraphs or dot-leader lines."""
    st_name = (p.style.name or "").lower() if p.style else ""
    if st_name.startswith("toc") or st_name == "table of figures":
        return True
    if re.search(r"<w:instrText[^>]*>[^<]*\bTOC\b", p._p.xml, re.IGNORECASE):
        return True
    if re.search(r"\.{4,}\s*(?:\d+|\.{2,})\s*$", text):
        return True
    return False


def paragraph_has_drawing(elem) -> bool:
    xml = elem.xml
    return ("<w:drawing" in xml) or ("<w:pict" in xml) or ("<v:imagedata" in xml)


def _scan_paragraph_cross_refs(p_elem, all_bookmarks: set[str]) -> dict:
    """Inspect a w:p element for live Word REF cross-references vs hard-coded unlinked
    mentions of 'Bảng X.Y', 'Biểu đồ X.Y', 'Hình X.Y', 'Sơ đồ X.Y'.

    Returns {'live_refs': int, 'broken_refs': list[str], 'unlinked': list[str]}.
    """
    live_refs = 0
    broken_refs: list[str] = []
    plain_parts: list[str] = []
    fld_stack: list[dict] = []

    def _walk(node) -> None:
        nonlocal live_refs
        for child in node:
            tag = child.tag.split("}")[-1]
            if tag == "fldSimple":
                instr = (child.get(qn("w:instr")) or "").strip()
                m_ref = re.match(r"^REF\s+(\S+)", instr, re.IGNORECASE)
                if m_ref:
                    target = m_ref.group(1)
                    live_refs += 1
                    txt_inside = "".join(t.text or "" for t in child.findall(".//" + qn("w:t")))
                    if target not in all_bookmarks or "error!" in txt_inside.lower():
                        broken_refs.append(f"{target} ('{txt_inside.strip()}')")
                    plain_parts.append(" ")
                    continue
                _walk(child)
            elif tag == "hyperlink":
                _walk(child)
            elif tag == "r":
                for sub in child:
                    stag = sub.tag.split("}")[-1]
                    if stag == "fldChar":
                        ftype = sub.get(qn("w:fldCharType"))
                        if ftype == "begin":
                            fld_stack.append({"instr": "", "phase": "instr", "result": ""})
                        elif ftype == "separate" and fld_stack:
                            fld_stack[-1]["phase"] = "result"
                        elif ftype == "end" and fld_stack:
                            f = fld_stack.pop()
                            m_ref = re.match(r"^\s*REF\s+(\S+)", f["instr"], re.IGNORECASE)
                            if m_ref:
                                target = m_ref.group(1)
                                live_refs += 1
                                if target not in all_bookmarks or "error!" in f["result"].lower():
                                    broken_refs.append(f"{target} ('{f['result'].strip()}')")
                            plain_parts.append(" ")
                    elif stag == "instrText" and fld_stack and fld_stack[-1]["phase"] == "instr":
                        fld_stack[-1]["instr"] += sub.text or ""
                    elif stag == "t":
                        txt = sub.text or ""
                        in_ref_result = any(
                            re.match(r"^\s*REF\b", f["instr"], re.IGNORECASE) and f["phase"] == "result"
                            for f in fld_stack
                        )
                        if in_ref_result:
                            for f in fld_stack:
                                if re.match(r"^\s*REF\b", f["instr"], re.IGNORECASE) and f["phase"] == "result":
                                    f["result"] += txt
                        else:
                            plain_parts.append(txt)

    _walk(p_elem)
    plain_text = "".join(plain_parts)
    unlinked = [
        m.group(0)
        for m in re.finditer(r"\b(?:Bảng|Biểu đồ|Hình|Sơ đồ)\s+\d+\.\d+\b", plain_text, re.IGNORECASE)
    ]
    return {"live_refs": live_refs, "broken_refs": broken_refs, "unlinked": unlinked}


def _extract_abbr_tokens(text: str) -> list[str]:
    """Extract candidate abbreviations (2+ uppercase/hyphenated tokens like PHN, BoNT-A, SNAP-25, WHO)."""
    # Strip bracketed citations [1], [2] and guidance notes [...]
    cleaned = re.sub(r"\[[^\]]*\]", " ", text)
    # Match tokens such as PHN, VZV, BoNT-A, SNAP-25, DN4, NeuPSIG, WHO, BN, NRS, TCA, SNRI
    pattern = re.compile(r"\b(?:[A-Z]{2,}(?:[-/][A-Z0-9]+)*|[A-Z][a-z]{1,4}[A-Z]{1,4}(?:-[A-Z0-9]+)?|[A-Z]{2,}\d+)\b")
    tokens = []
    for m in pattern.finditer(cleaned):
        tok = m.group(0)
        if tok in ABBR_WHITELIST or norm_key(tok).upper() in ABBR_WHITELIST:
            continue
        # Skip pure ALL-CAPS Vietnamese words/headings (handled separately) or 2-letter prepositions
        if len(tok) == 2 and tok in ("ĐH", "TP", "BỘ", "SỐ", "VÀ"):
            continue
        tokens.append(tok)
    return tokens


def inspect_typography_and_structure(doc: Document, findings: list[Finding]) -> dict:
    defaults = get_doc_defaults(doc)
    font_counts: Counter[str] = Counter()
    body_size_counts: Counter[float] = Counter()
    body_line_spacing_counts: Counter[str] = Counter()
    char_spacing_violations = 0
    char_scale_violations = 0
    inline_bold_paras: list[tuple[int, str]] = []

    found_chapters: list[str] = []
    front_matter_found: set[str] = set()
    dynamic_tof_labels: set[str] = set()
    subsection_depth_errors: list[tuple[int, str]] = []
    caption_records: list[dict] = []
    manual_caption_count = 0
    source_line_issues: list[str] = []
    breakable_end_cite_paras: list[tuple[int, str]] = []
    live_cross_refs = 0
    broken_cross_refs: list[tuple[int, str]] = []
    unlinked_cross_refs: list[tuple[int, str]] = []
    all_bookmarks = {
        bm.get(qn("w:name"))
        for bm in doc.element.body.findall(".//" + qn("w:bookmarkStart"))
        if bm.get(qn("w:name"))
    }

    in_main_body = False
    in_references = False
    current_zone = "front"  # front | intro | chapter | conclusion | recommendation | references | appendix
    current_chapter_num: Optional[int] = None
    h1_ml_start = get_heading1_multilevel_start(doc)
    h1_ml_counter = 0

    zone_texts: dict[str, list[str]] = {
        "intro": [],
        "chapter": [],
        "conclusion": [],
        "recommendation": [],
        "headings": [],
    }

    body_children = list(doc.element.body)
    para_map = {p._p: p for p in doc.paragraphs}

    for child_idx, elem in enumerate(body_children):
        tag = elem.tag.split("}")[-1]
        if tag != "p":
            continue
        p = para_map.get(elem)
        if p is None:
            continue

        # Detect dynamic TOC \c "<label>" Table of Figures fields even before Word updates placeholder text
        for m_tof in re.finditer(r'TOC[^<]*\\c\s+"([^"]+)"', elem.xml, re.IGNORECASE):
            dynamic_tof_labels.add(norm_key(m_tof.group(1)))

        # Check DrawingML flowchart textboxes missing firstLine="0" (runs even when p.text is empty)
        if in_main_body and "<wps:txbx>" in elem.xml and 'firstLine="0"' not in elem.xml:
            findings.append(
                Finding(
                    "WARNING",
                    "4.3 Căn giữa chữ trong Sơ đồ",
                    "Các đoạn văn trong hộp DrawingML của Sơ đồ chưa đặt w:ind firstLine='0', dễ kế thừa thụt đầu dòng từ Normal làm chữ trong hộp bị lệch sang phải.",
                    f"Đoạn #{child_idx}",
                )
            )

        text = p.text.strip()
        if not text:
            continue

        nk = norm_key(text)
        st_name_low = (p.style.name or "").lower() if p.style else ""
        st_id = p.style.style_id if p.style else ""

        # Front matter detection
        if "loi cam doan" in nk:
            front_matter_found.add("LỜI CAM ĐOAN")
        elif nk == "muc luc":
            front_matter_found.add("MỤC LỤC")
        elif "danh muc" in nk and "viet tat" in nk:
            front_matter_found.add("DANH MỤC CHỮ VIẾT TẮT")
        elif nk.startswith("danh muc") and "bang" in nk:
            front_matter_found.add("DANH MỤC BẢNG")
        elif nk.startswith("danh muc") and "bieu do" in nk:
            front_matter_found.add("DANH MỤC BIỂU ĐỒ")
        elif nk.startswith("danh muc") and ("hinh" in nk or "anh" in nk):
            front_matter_found.add("DANH MỤC HÌNH")
        elif nk.startswith("danh muc") and "so do" in nk:
            front_matter_found.add("DANH MỤC SƠ ĐỒ")

        if is_toc_paragraph(p, text):
            continue

        # Major section transitions (supports both manual "Chương X." and Multilevel List Heading 1)
        is_explicit_chapter = bool(re.match(r"^chuong\s*(\d+)\s*[\.:]\s*\S", nk) and len(text) < 120 and not text.endswith("."))
        is_ml_chapter = (
            h1_ml_start is not None
            and st_id == "Heading1"
            and not re.match(r"^(?:dat van de|mo dau|ket luan|kien nghi|tai lieu tham khao|phu luc)\b", nk)
            and len(text) < 120
        )

        if re.match(r"^(?:dat van de|mo dau(?:\s*\(dat van de\))?)\s*:?$", nk):
            in_main_body = True
            in_references = False
            current_zone = "intro"
            current_chapter_num = None
            found_chapters.append(text)
        elif is_explicit_chapter:
            m_ch = re.match(r"^chuong\s*(\d+)\b", nk)
            current_chapter_num = int(m_ch.group(1)) if m_ch else None
            in_main_body = True
            in_references = False
            current_zone = "chapter"
            found_chapters.append(text)
        elif is_ml_chapter:
            current_chapter_num = h1_ml_start + h1_ml_counter
            h1_ml_counter += 1
            in_main_body = True
            in_references = False
            current_zone = "chapter"
            found_chapters.append(f"Chương {current_chapter_num}. {text}")
        elif re.match(r"^ket luan\s*:?$", nk):
            in_main_body = True
            in_references = False
            current_zone = "conclusion"
            current_chapter_num = None
            found_chapters.append(text)
        elif re.match(r"^kien nghi(?:\s+ve\s+viec\s+ung\s+dung.*)?\s*:?$", nk) and not text.endswith("."):
            in_main_body = True
            in_references = False
            current_zone = "recommendation"
            current_chapter_num = None
            found_chapters.append(text)
        elif re.match(r"^tai lieu tham khao\s*:?$", nk):
            in_main_body = True
            in_references = True
            current_zone = "references"
            current_chapter_num = None
            found_chapters.append(text)
        elif re.match(r"^(?:phu luc(?:\s+\d+.*)?|mau gay luan van.*)$", nk) and len(text) < 90 and not text.endswith("."):
            in_main_body = False
            in_references = False
            current_zone = "appendix"
            current_chapter_num = None
            if nk.startswith("phu luc"):
                found_chapters.append(text)

        # Subsection numbering depth & outline-note check (4.2: max 4 digits, first digit = chapter)
        if in_main_body and not in_references:
            m_sub = re.match(r"^(\d+(?:\.\d+){1,6})\.?\s+\S", text)
            is_heading_style = st_name_low.startswith("heading")
            if is_heading_style and st_id in ("Heading5", "Heading6", "Heading7", "Heading8", "Heading9"):
                subsection_depth_errors.append((child_idx, text[:80]))
                findings.append(
                    Finding(
                        "ERROR",
                        "4.2 Tiểu mục",
                        f"Tiểu mục dùng style {st_id} vượt quá 4 cấp cho phép: '{text[:80]}'",
                        f"Đoạn #{child_idx}",
                    )
                )
            if m_sub and not re.match(r"^(bang|hinh|bieu do|so do|anh|phuong trinh)\b", nk):
                num_str = m_sub.group(1)
                parts = num_str.split(".")
                if len(parts) > 4:
                    subsection_depth_errors.append((child_idx, text[:80]))
                    findings.append(
                        Finding(
                            "ERROR",
                            "4.2 Tiểu mục",
                            f"Tiểu mục vượt quá 4 cấp chữ số ({len(parts)} cấp): '{text[:80]}'",
                            f"Đoạn #{child_idx}",
                        )
                    )
                elif current_chapter_num is not None and int(parts[0]) != current_chapter_num:
                    findings.append(
                        Finding(
                            "WARNING",
                            "4.2 Tiểu mục",
                            f"Tiểu mục '{num_str}' không khớp số chương hiện tại (Chương {current_chapter_num}): '{text[:70]}'",
                            f"Đoạn #{child_idx}",
                        )
                    )
            if (is_heading_style or m_sub) and not re.match(r"^(bang|hinh|bieu do|so do|anh|phuong trinh)\b", nk):
                zone_texts["headings"].append(text)
                if re.search(r"\(\s*(?:mục tiêu|phương án|tạo điểm mới)\b[^)]*\)", text, re.IGNORECASE):
                    findings.append(
                        Finding(
                            "WARNING",
                            "4.2 Tên tiểu mục",
                            f"Tiểu mục '{text[:80]}' có mở ngoặc ghi chú kiểu dàn ý; nên bỏ ngoặc và đặt tên nội dung khoa học trực tiếp.",
                            f"Đoạn #{child_idx}",
                        )
                    )

        # Caption checks (4.3: Tables above, Figures/Charts/Flowcharts below, native SEQ fields + Caption style)
        m_cap = re.match(r"^(Bảng|Hình|Biểu đồ|Sơ đồ|Ảnh|Phương trình)\s+(\d+(?:\.\d+)?)\.?\s*(.*)$", text, re.IGNORECASE)
        if m_cap and in_main_body and not in_references:
            kind_raw, num_part, rest = m_cap.group(1), m_cap.group(2), m_cap.group(3)
            kind_norm = norm_key(kind_raw)
            has_chapter_num = "." in num_part
            has_seq = paragraph_has_seq_field(p)
            st_info_cap = resolve_style_chain(p.style, defaults)

            if not has_chapter_num:
                findings.append(
                    Finding(
                        "ERROR",
                        "4.3 Đánh số bảng/hình",
                        f"'{kind_raw} {num_part}' chưa đánh số gắn với số chương (ví dụ {kind_raw} 3.1.).",
                        f"Đoạn #{child_idx}",
                    )
                )
            elif current_chapter_num is not None and int(num_part.split(".")[0]) != current_chapter_num:
                findings.append(
                    Finding(
                        "WARNING",
                        "4.3 Đánh số bảng/hình",
                        f"'{kind_raw} {num_part}' không khớp số Chương {current_chapter_num}.",
                        f"Đoạn #{child_idx}",
                    )
                )

            if not has_seq:
                manual_caption_count += 1
            if st_name_low not in ("caption", "hvqy_tenhinh"):
                findings.append(
                    Finding(
                        "WARNING",
                        "4.3 Style Caption",
                        f"Đầu đề '{text[:70]}' đang dùng style '{p.style.name if p.style else 'None'}'; nên dùng style 'Caption' (cho Bảng) hoặc 'HVQY_TenHinh' (cho Hình/Biểu đồ/Sơ đồ).",
                        f"Đoạn #{child_idx}",
                    )
                )

            if kind_norm == "bang":
                next_tags = [e.tag.split("}")[-1] for e in body_children[child_idx + 1 : child_idx + 3]]
                prev_tags = [e.tag.split("}")[-1] for e in body_children[max(0, child_idx - 2) : child_idx]]
                if "tbl" not in next_tags and "tbl" in prev_tags:
                    findings.append(
                        Finding(
                            "ERROR",
                            "4.3 Vị trí đầu đề bảng",
                            f"Đầu đề '{text[:70]}' có vẻ đặt phía DƯỚI bảng; quy định yêu cầu đầu đề bảng ghi PHÍA TRÊN bảng.",
                            f"Đoạn #{child_idx}",
                        )
                    )
                cap_issues = []
                if text.rstrip().endswith("."):
                    cap_issues.append("không nên có dấu chấm '.' ở cuối tên bảng")
                eff_kwn = p.paragraph_format.keep_with_next if p.paragraph_format.keep_with_next is not None else st_info_cap["keep_with_next"]
                if not eff_kwn:
                    cap_issues.append("nên bật keep_with_next để không tách rời khỏi bảng")
                non_empty_cap_runs = [r for r in p.runs if r.text.strip()]
                if len(non_empty_cap_runs) >= 2:
                    first_bold = non_empty_cap_runs[0].bold if non_empty_cap_runs[0].bold is not None else st_info_cap["bold"]
                    if not first_bold:
                        cap_issues.append("cụm 'Bảng X.Y.' chưa in đậm")
                    last_run = non_empty_cap_runs[-1]
                    last_bold = last_run.bold if last_run.bold is not None else st_info_cap["bold"]
                    last_italic = last_run.italic if last_run.italic is not None else st_info_cap["italic"]
                    if last_bold:
                        cap_issues.append("tên bảng phải in thẳng, không in đậm")
                    if last_italic:
                        cap_issues.append("tên bảng phải in thẳng, không in nghiêng")
                if re.search(r"\(\s*(?:mục tiêu|phương án|tạo điểm mới)\b[^)]*\)", text, re.IGNORECASE):
                    cap_issues.append("không nên chèn ghi chú dàn ý trong ngoặc đơn (Mục tiêu/Phương án...) ở cuối đầu đề")
                if cap_issues:
                    findings.append(
                        Finding(
                            "WARNING",
                            "4.3 Định dạng tên bảng",
                            f"'{text[:70]}': " + "; ".join(cap_issues) + ".",
                            f"Đoạn #{child_idx}",
                        )
                    )
            elif kind_norm in ("hinh", "anh", "bieu do", "so do"):
                next_has_img = any(paragraph_has_drawing(e) for e in body_children[child_idx + 1 : child_idx + 3])
                prev_has_img = any(paragraph_has_drawing(e) for e in body_children[max(0, child_idx - 2) : child_idx])
                if next_has_img and not prev_has_img:
                    findings.append(
                        Finding(
                            "ERROR",
                            "4.3 Vị trí đầu đề hình/biểu đồ",
                            f"Đầu đề '{text[:70]}' có vẻ đặt phía TRÊN hình/biểu đồ; quy định yêu cầu ghi PHÍA DƯỚI của chúng.",
                            f"Đoạn #{child_idx}",
                        )
                    )
                if re.search(r"\(\s*(?:mục tiêu|phương án|tạo điểm mới)\b[^)]*\)", text, re.IGNORECASE):
                    findings.append(
                        Finding(
                            "WARNING",
                            "4.3 Định dạng tên hình/sơ đồ",
                            f"Đầu đề '{text[:75]}' có ghi chú dàn ý trong ngoặc đơn; nên viết ngắn gọn, trang trọng.",
                            f"Đoạn #{child_idx}",
                        )
                    )
                if kind_norm == "so do":
                    prev_elems = body_children[max(0, child_idx - 2) : child_idx]
                    if any(("<a:blip" in e.xml or "<v:imagedata" in e.xml) for e in prev_elems):
                        findings.append(
                            Finding(
                                "WARNING",
                                "4.3 Sơ đồ nghiên cứu chỉnh sửa được",
                                f"'{text[:70]}' đang dùng ảnh tĩnh (PNG/JPG); quy chuẩn HVQY khuyến nghị dựng bằng Word Shapes gốc để chỉnh sửa trực tiếp trong Word.",
                                f"Đoạn #{child_idx}",
                            )
                        )
            caption_records.append({"kind": kind_raw, "number": num_part, "seq_field": has_seq, "text": text[:90]})

        # Source citation line check (* Nguồn: ... italic, 12pt, contains [n])
        if re.match(r"^\*?\s*nguon\s*:", nk):
            st_info = resolve_style_chain(p.style, defaults)
            non_empty_runs = [r for r in p.runs if r.text.strip()]
            is_italic = all((r.italic is True) or (r.italic is None and st_info["italic"]) for r in non_empty_runs) if non_empty_runs else False
            sizes = {round(r.font.size.pt, 1) if r.font.size else st_info["size_pt"] for r in non_empty_runs}
            issues = []
            if not text.lstrip().startswith("*"):
                issues.append("thiếu dấu '*' đầu dòng theo mẫu '* Nguồn: ...'")
            if not is_italic:
                issues.append("chưa in nghiêng")
            if sizes and not all(s is not None and abs(s - 12.0) <= 0.5 for s in sizes):
                issues.append(f"cỡ chữ {sorted(s for s in sizes if s)} pt (mẫu chuẩn 12 pt)")
            if not re.search(r"\[\d+\]", text):
                issues.append("thiếu [số tài liệu tham khảo]")
            if issues:
                msg = f"Dòng nguồn '{text[:70]}': " + "; ".join(issues)
                source_line_issues.append(msg)
                findings.append(Finding("WARNING", "4.3 Trích dẫn nguồn bảng/hình", msg, f"Đoạn #{child_idx}"))
            continue

        # Collect prose text by zone for abbreviation checks
        is_guidance_note = text.startswith("[") and text.endswith("]")
        is_heading_para = (
            st_name_low.startswith("heading")
            or st_id == "HVQY_PhanChinh"
            or bool(re.match(r"^(?:dat van de|mo dau|chuong\s*\d+|ket luan|kien nghi|tai lieu tham khao|phu luc)\b", nk))
            or bool(re.match(r"^\d+(?:\.\d+){1,4}\.?\s+\S", text))
            or bool(re.match(r"^(?:bang|hinh|bieu do|so do|anh|phuong trinh)\s+\d+", nk))
        )
        if in_main_body and not in_references and not is_heading_para and not is_guidance_note:
            if current_zone in zone_texts:
                zone_texts[current_zone].append(text)
            # Check live REF cross-references vs hard-coded 'Bảng X.Y / Biểu đồ X.Y / Hình X.Y / Sơ đồ X.Y'
            xref = _scan_paragraph_cross_refs(elem, all_bookmarks)
            live_cross_refs += xref["live_refs"]
            for br in xref["broken_refs"]:
                broken_cross_refs.append((child_idx, br))
            for ul in xref["unlinked"]:
                unlinked_cross_refs.append((child_idx, ul))

        # Typography & spacing inspection for main body paragraphs
        if in_main_body:
            st_info = resolve_style_chain(p.style, defaults)
            ls = p.paragraph_format.line_spacing
            lsr = p.paragraph_format.line_spacing_rule
            if ls is None and lsr is None:
                eff_ls = st_info["line_spacing"]
            elif lsr == WD_LINE_SPACING.ONE_POINT_FIVE:
                eff_ls = 1.5
            elif isinstance(ls, (int, float)):
                eff_ls = round(float(ls), 2)
            else:
                eff_ls = None

            if not is_guidance_note:
                body_line_spacing_counts[str(eff_ls) if eff_ls is not None else "unknown/exact"] += 1

            # Check standalone flat-text math formulas (e.g. '√(...)' or 'Z... / (...)' without OMML m:oMath)
            if not in_references and not is_heading_para and not is_guidance_note:
                if "<m:oMath" not in elem.xml and (
                    ("√" in text and "/" in text)
                    or (re.match(r"^[nN]\d?\s*=", text) and "/" in text)
                ):
                    findings.append(
                        Finding(
                            "WARNING",
                            "4.3 Công thức toán học (Word Equation OMML)",
                            f"Phát hiện công thức gõ bằng chữ phẳng ('{text[:65]}…'); nên dùng Word Equation gốc (OMML Cambria Math 14 pt) có phân số xếp tầng và dấu căn chuẩn.",
                            f"Đoạn #{child_idx}",
                        )
                    )
            if not in_references and not is_heading_para and not is_guidance_note:
                if re.search(r" \[\d+\]\s*[\.;]?\s*$", p.text):
                    breakable_end_cite_paras.append((child_idx, text[-35:]))

            if not in_references and not is_heading_para and not is_guidance_note and len(text) >= 35:
                non_empty_runs = [r for r in p.runs if r.text.strip()]
                bold_runs = [r for r in non_empty_runs if r.bold is True]
                non_bold_runs = [r for r in non_empty_runs if not r.bold]
                if bold_runs and non_bold_runs:
                    inline_bold_paras.append((child_idx, text[:75]))

            for r in p.runs:
                if not r.text.strip():
                    continue
                rpr = r._r.find(qn("w:rPr"))
                if rpr is not None:
                    sp_el = rpr.find(qn("w:spacing"))
                    if sp_el is not None:
                        val = sp_el.get(qn("w:val"))
                        if val is not None and int(val) != 0:
                            char_spacing_violations += 1
                    w_el = rpr.find(qn("w:w"))
                    if w_el is not None:
                        val = w_el.get(qn("w:val"))
                        if val is not None and int(val) != 100:
                            char_scale_violations += 1

                r_font = r.font.name or st_info["font"] or "Unknown"
                if r_font.lower() == "cambria math":
                    continue
                font_counts[r_font] += len(r.text)

                if not is_guidance_note:
                    r_size = round(r.font.size.pt, 1) if r.font.size is not None else st_info["size_pt"]
                    if r_size is not None:
                        body_size_counts[r_size] += len(r.text)

    if manual_caption_count > 0:
        findings.append(
            Finding(
                "WARNING",
                "4.3 Caption tự động",
                f"Phát hiện {manual_caption_count}/{len(caption_records)} đầu đề bảng/hình/biểu đồ/sơ đồ đang gõ tay thủ công, chưa dùng trường SEQ của Word (không tự cập nhật được Danh mục qua Table of Figures).",
                "Đầu đề bảng/hình",
            )
        )

    # Evaluate font compliance
    total_chars = sum(font_counts.values())
    if total_chars > 0:
        tnr_chars = sum(v for k, v in font_counts.items() if k.lower() == "times new roman")
        tnr_pct = round(100.0 * tnr_chars / total_chars, 1)
        non_tnr = {k: v for k, v in font_counts.items() if k.lower() != "times new roman"}
        if non_tnr:
            findings.append(
                Finding(
                    "ERROR" if tnr_pct < 95.0 else "WARNING",
                    "4.1 Phông chữ",
                    f"Phát hiện chữ không dùng Times New Roman ({100 - tnr_pct:.1f}% nội dung chính): {list(non_tnr.keys())}.",
                    "Nội dung chính",
                )
            )
    else:
        tnr_pct = None

    total_sized = sum(body_size_counts.values())
    if total_sized > 0:
        pt14_chars = body_size_counts.get(14.0, 0)
        pt14_pct = round(100.0 * pt14_chars / total_sized, 1)
        other_sizes = {k: v for k, v in body_size_counts.items() if abs(k - 14.0) > 0.1}
        if other_sizes and pt14_pct < 95.0:
            findings.append(
                Finding(
                    "WARNING" if pt14_pct >= 80.0 else "ERROR",
                    "4.1 Cỡ chữ",
                    f"Tỷ lệ nội dung cỡ chữ 14 pt đạt {pt14_pct}%; các cỡ chữ khác xuất hiện: {sorted(other_sizes.keys())} pt.",
                    "Nội dung chính",
                )
            )
    else:
        pt14_pct = None

    total_ls_paras = sum(body_line_spacing_counts.values())
    if total_ls_paras > 0:
        ls15 = body_line_spacing_counts.get("1.5", 0)
        ls15_pct = round(100.0 * ls15 / total_ls_paras, 1)
        if ls15_pct < 90.0:
            findings.append(
                Finding(
                    "ERROR" if ls15_pct < 70.0 else "WARNING",
                    "4.1 Dãn dòng",
                    f"Chỉ {ls15_pct}% đoạn nội dung chính dùng dãn dòng 1,5 lines (phân bố: {dict(body_line_spacing_counts)}).",
                    "Nội dung chính",
                )
            )
    else:
        ls15_pct = None

    if char_spacing_violations > 0 or char_scale_violations > 0:
        findings.append(
            Finding(
                "ERROR",
                "4.1 Mật độ chữ",
                f"Phát hiện nén/kéo dãn chữ: {char_spacing_violations} run thay đổi khoảng cách chữ (w:spacing≠0), {char_scale_violations} run co dãn tỷ lệ ngang (w:w≠100%).",
                "Nội dung chính",
            )
        )

    if inline_bold_paras:
        samples = "; ".join(f"đoạn #{i} ('{s}…')" for i, s in inline_bold_paras[:3])
        findings.append(
            Finding(
                "WARNING",
                "4.1 In đậm trong văn xuôi",
                f"Phát hiện {len(inline_bold_paras)} đoạn văn xuôi/gạch đầu dòng có in đậm rải rác giữa câu hoặc đầu mục ({samples}). Văn xuôi luận văn chuẩn HVQY dùng chữ đứng in thường đồng nhất.",
                "Nội dung chính",
            )
        )

    if breakable_end_cite_paras:
        samples = "; ".join(f"đoạn #{i} ('…{s}')" for i, s in breakable_end_cite_paras[:4])
        findings.append(
            Finding(
                "WARNING",
                "4.1 Chống rớt trích dẫn cuối đoạn",
                f"Phát hiện {len(breakable_end_cite_paras)} đoạn có khoảng trắng ngắt dòng thường ngay trước trích dẫn cuối đoạn ({samples}); nên dùng khoảng trắng không ngắt dòng (\\u00A0 / Ctrl+Shift+Space) trước [n] để tránh rớt riêng '[n].' xuống dòng cuối.",
                "Nội dung chính",
            )
        )

    if broken_cross_refs:
        samples = "; ".join(f"đoạn #{i}: {b}" for i, b in broken_cross_refs[:5])
        findings.append(
            Finding(
                "ERROR",
                "4.3 Liên kết chéo lỗi",
                f"Phát hiện {len(broken_cross_refs)} trường liên kết chéo (Cross-reference REF) bị hỏng hoặc thiếu Bookmark đích ({samples}).",
                "Liên kết chéo",
            )
        )

    if unlinked_cross_refs:
        samples = ", ".join(f"'{u}' (đoạn #{i})" for i, u in unlinked_cross_refs[:6])
        findings.append(
            Finding(
                "WARNING",
                "4.3 Liên kết chéo bảng/biểu đồ/hình/sơ đồ",
                f"Phát hiện {len(unlinked_cross_refs)} vị trí nhắc đến bảng/biểu đồ/hình/sơ đồ bằng chữ gõ tay chưa gắn Cross-reference tự động ({samples}). Toàn bộ văn bản (kể cả Chương 3 Kết quả và Chương 4 Bàn luận) cần dùng trường REF liên kết chéo để số tự cập nhật khi thêm/xóa bảng hoặc biểu đồ.",
                "Nội dung chính",
            )
        )

    # Abbreviation audit (7 HVQY / medical thesis rules)
    abbr_info = inspect_abbreviations(doc, zone_texts, findings)

    # Detect layout option (PA1 vs PA2)
    ch_norms = [norm_key(c) for c in found_chapters]
    has_ch3_combined = any("ket qua" in c and "ban luan" in c for c in ch_norms)
    has_ch4 = any(re.match(r"^chuong\s*4\b", c) for c in ch_norms)
    if has_ch4:
        detected_option = "Phương án 1 (4 chương)"
    elif has_ch3_combined:
        detected_option = "Phương án 2 (3 chương gộp KQ & BL)"
    else:
        detected_option = "Chưa xác định đầy đủ"
        findings.append(
            Finding(
                "WARNING",
                "3. Bố cục luận văn",
                f"Chưa nhận diện đủ khung chương chuẩn PA1 hoặc PA2 (các mục tìm thấy: {found_chapters}).",
                "Cấu trúc chương",
            )
        )

    required_front = ["LỜI CAM ĐOAN", "MỤC LỤC", "DANH MỤC CHỮ VIẾT TẮT", "DANH MỤC BẢNG"]
    missing_front = [x for x in required_front if x not in front_matter_found]
    if missing_front:
        findings.append(
            Finding(
                "WARNING",
                "4.5 Phần đầu luận văn",
                f"Chưa thấy các mục phần đầu: {', '.join(missing_front)}.",
                "Phần đầu luận văn",
            )
        )

    return {
        "detected_option": detected_option,
        "chapters_found": found_chapters,
        "front_matter_found": sorted(front_matter_found),
        "dynamic_tof_labels": sorted(dynamic_tof_labels),
        "tnr_font_pct": tnr_pct,
        "size_14pt_pct": pt14_pct,
        "line_spacing_1_5_pct": ls15_pct,
        "char_spacing_violations": char_spacing_violations,
        "char_scale_violations": char_scale_violations,
        "captions_detected": len(caption_records),
        "manual_captions": manual_caption_count,
        "live_cross_refs": live_cross_refs,
        "unlinked_cross_refs": len(unlinked_cross_refs),
        "broken_cross_refs": len(broken_cross_refs),
        "abbreviations": abbr_info,
    }


def inspect_abbreviations(doc: Document, zone_texts: dict[str, list[str]], findings: list[Finding]) -> dict:
    """Audit the 7 HVQY medical thesis abbreviation rules:
    1. Prohibited/restricted zones: Đặt vấn đề, Kết luận, Kiến nghị, Headings.
    2. Frequency >= 3 occurrences for abbreviations.
    3. First-use expansion '(ABBR)' in main body even when Abbreviations table exists.
    4. 1-to-1 two-way match between Abbreviations table and main body.
    5. Alphabetical order (ABC) in the Abbreviations table.
    """
    table_abbrs: list[str] = []
    abbr_table_found = False

    for tbl in doc.tables:
        if len(tbl.rows) >= 2 and len(tbl.columns) >= 2:
            hdr_text = norm_key(" ".join(c.text for c in tbl.rows[0].cells))
            if "viet tat" in hdr_text and "day du" in hdr_text:
                abbr_table_found = True
                abbr_col = (
                    1
                    if len(tbl.columns) >= 3
                    and ("tt" in norm_key(tbl.rows[0].cells[0].text) or "stt" in norm_key(tbl.rows[0].cells[0].text))
                    else 0
                )
                table_abbrs = [r.cells[abbr_col].text.strip() for r in tbl.rows[1:] if r.cells[abbr_col].text.strip()]
                sorted_abbrs = sorted(table_abbrs, key=lambda s: norm_key(s))
                if table_abbrs != sorted_abbrs:
                    findings.append(
                        Finding(
                            "WARNING",
                            "4.3 Viết tắt (Thứ tự ABC)",
                            f"Danh mục chữ viết tắt chưa xếp đúng thứ tự ABC (hiện tại: {table_abbrs[:8]}...).",
                            "Bảng chữ viết tắt",
                        )
                    )
                break

    # Gather main body text (Chapters + tables inside chapters)
    chapter_text = "\n".join(zone_texts.get("chapter", []))
    intro_text = "\n".join(zone_texts.get("intro", []))
    conclusion_text = "\n".join(zone_texts.get("conclusion", []))
    rec_text = "\n".join(zone_texts.get("recommendation", []))
    all_main_text = "\n".join([intro_text, chapter_text, conclusion_text, rec_text])

    # Check prohibited/restricted zones
    for z_key, z_label, z_text in [
        ("intro", "Đặt vấn đề", intro_text),
        ("conclusion", "Kết luận", conclusion_text),
        ("recommendation", "Kiến nghị", rec_text),
    ]:
        if not z_text.strip():
            continue
        found_toks = sorted(set(_extract_abbr_tokens(z_text)))
        if found_toks:
            findings.append(
                Finding(
                    "WARNING",
                    f"4.3 Viết tắt ({z_label})",
                    f"Phát hiện chữ viết tắt trong phần {z_label}: {', '.join(found_toks[:8])}. Quy chuẩn y khoa yêu cầu tránh/không viết tắt trong Đặt vấn đề, Mục tiêu, Kết luận và Kiến nghị.",
                    z_label,
                )
            )

    # Check headings (excluding uppercase chapter titles)
    heading_abbrs = []
    for h_txt in zone_texts.get("headings", []):
        if h_txt == h_txt.upper():
            continue
        toks = _extract_abbr_tokens(h_txt)
        if toks:
            heading_abbrs.extend(toks)
    if heading_abbrs:
        findings.append(
            Finding(
                "WARNING",
                "4.3 Viết tắt (Tiêu đề mục)",
                f"Phát hiện chữ viết tắt trong tiêu đề tiểu mục: {', '.join(sorted(set(heading_abbrs))[:6])}. Nên viết đầy đủ trên tiêu đề mục/Mục lục.",
                "Tiêu đề mục",
            )
        )

    unused_in_body: list[str] = []
    rare_abbrs: list[str] = []
    unexpanded_first_use: list[str] = []
    missing_from_table: list[str] = []

    if abbr_table_found and all_main_text.strip():
        for abbr in table_abbrs:
            pat = re.compile(rf"(?<![A-Za-z0-9]){re.escape(abbr)}(?![A-Za-z0-9])")
            matches = list(pat.finditer(all_main_text))
            cnt = len(matches)
            if cnt == 0:
                unused_in_body.append(abbr)
            else:
                if cnt < 3:
                    rare_abbrs.append(f"{abbr} ({cnt} lần)")
                # Check whether first occurrence is introduced inside parentheses '(... ABBR)' or '(ABBR)'
                first_pos = matches[0].start()
                ctx = all_main_text[max(0, first_pos - 45) : min(len(all_main_text), first_pos + len(abbr) + 4)]
                if not re.search(rf"\([^)]*{re.escape(abbr)}\s*\)", ctx):
                    unexpanded_first_use.append(abbr)

        # Check recurring abbreviations in main text missing from table
        body_counts = Counter(_extract_abbr_tokens(all_main_text))
        table_set = set(table_abbrs)
        for tok, cnt in body_counts.items():
            if cnt >= 3 and tok not in table_set:
                missing_from_table.append(f"{tok} ({cnt} lần)")

    if unused_in_body:
        findings.append(
            Finding(
                "WARNING",
                "4.3 Viết tắt (Đối khớp 1–1)",
                f"Có {len(unused_in_body)} ký hiệu trong Danh mục chữ viết tắt nhưng không xuất hiện trong nội dung chính: {', '.join(unused_in_body[:8])}.",
                "Bảng chữ viết tắt",
            )
        )
    if rare_abbrs:
        findings.append(
            Finding(
                "WARNING",
                "4.3 Viết tắt (Tần suất < 3 lần)",
                f"Các chữ viết tắt chỉ xuất hiện dưới 3 lần trong nội dung chính (nên viết đầy đủ, không viết tắt): {', '.join(rare_abbrs[:8])}.",
                "Nội dung chính",
            )
        )
    if unexpanded_first_use:
        findings.append(
            Finding(
                "WARNING",
                "4.3 Viết tắt (Chưa giải nghĩa lần đầu)",
                f"Các chữ viết tắt xuất hiện lần đầu trong bài chưa viết đầy đủ kèm mở ngoặc `(...)`: {', '.join(unexpanded_first_use[:8])}.",
                "Nội dung chính",
            )
        )
    if missing_from_table:
        findings.append(
            Finding(
                "WARNING",
                "4.3 Viết tắt (Thiếu trong danh mục)",
                f"Các chữ viết tắt lặp ≥ 3 lần trong bài nhưng chưa có trong Danh mục chữ viết tắt: {', '.join(missing_from_table[:8])}.",
                "Bảng chữ viết tắt",
            )
        )

    return {
        "table_found": abbr_table_found,
        "table_count": len(table_abbrs),
        "unused_in_body": unused_in_body,
        "rare_under_3": rare_abbrs,
        "unexpanded_first_use": unexpanded_first_use,
        "missing_from_table": missing_from_table,
    }


def inspect_pdf_pages(pdf_path: Path, findings: list[Finding]) -> dict:
    """Measure exact main-body and per-chapter page counts from an exported PDF."""
    try:
        from pypdf import PdfReader
    except ImportError:
        findings.append(Finding("INFO", "1. Số trang", "Không thể kiểm tra PDF vì thiếu thư viện pypdf.", str(pdf_path)))
        return {}

    reader = PdfReader(str(pdf_path))
    total_pages = len(reader.pages)
    markers: list[tuple[str, int]] = []
    seen_keys: set[str] = set()

    patterns = [
        ("Đặt vấn đề", r"(?m)^\s*(?:đặt vấn đề|mở đầu)\s*$"),
        ("Chương 1", r"(?m)^\s*chương\s*1\b"),
        ("Chương 2", r"(?m)^\s*chương\s*2\b"),
        ("Chương 3", r"(?m)^\s*chương\s*3\b"),
        ("Chương 4", r"(?m)^\s*chương\s*4\b"),
        ("Kết luận", r"(?m)^\s*kết luận\s*$"),
        ("Kiến nghị", r"(?m)^\s*kiến nghị\s*$"),
        ("Tài liệu tham khảo", r"(?m)^\s*tài liệu tham khảo\s*$"),
        ("Phụ lục", r"(?m)^\s*phụ lục\s*$"),
    ]

    for p_idx, page in enumerate(reader.pages, start=1):
        txt = page.extract_text() or ""
        first_chunk = "\n".join(txt.splitlines()[:12])
        if re.search(r"(?i)mục\s+lục", first_chunk) and txt.count("...") >= 3:
            continue
        for label, pat in patterns:
            if label not in seen_keys and re.search(pat, first_chunk, re.IGNORECASE):
                seen_keys.add(label)
                markers.append((label, p_idx))

    page_spans: dict[str, int] = {}
    for i, (label, start_p) in enumerate(markers):
        end_p = markers[i + 1][1] if i + 1 < len(markers) else total_pages + 1
        page_spans[label] = max(1, end_p - start_p)

    start_main = next((p for lbl, p in markers if lbl == "Đặt vấn đề"), None)
    end_main = next((p for lbl, p in markers if lbl in ("Tài liệu tham khảo", "Phụ lục")), None)
    main_pages = (end_main - start_main) if (start_main and end_main and end_main > start_main) else None

    if main_pages is not None:
        if main_pages < 50 or main_pages > 70:
            findings.append(
                Finding(
                    "WARNING",
                    "1. Khối lượng luận văn",
                    f"Nội dung chính dài {main_pages} trang A4 (quy định HVQY BSNT khoảng 50–70 trang, không gồm mục lục, danh mục, TLTK và phụ lục).",
                    str(pdf_path.name),
                )
            )

    return {
        "pdf_total_pages": total_pages,
        "main_body_pages": main_pages,
        "section_start_pages": dict(markers),
        "section_page_counts": page_spans,
    }


def render_markdown_report(result: dict) -> str:
    st_res = result.get("styles_theme", {})
    lines = [
        "# Báo cáo thẩm định hình thức luận văn BSNT — Học viện Quân y",
        f"- **Tệp kiểm tra:** `{result['file']}`",
        f"- **Bố cục nhận diện:** {result['structure']['detected_option']}",
        f"- **Phông Times New Roman:** {result['structure']['tnr_font_pct']}% | **Cỡ 14 pt:** {result['structure']['size_14pt_pct']}% | **Dãn dòng 1,5:** {result['structure']['line_spacing_1_5_pct']}%",
        f"- **Word Styles & Tự động hóa:** Theme leaks=`{len(st_res.get('style_theme_leaks', []))}` | Multilevel Heading=`{st_res.get('heading1_multilevel_bound')}` | Captions=`{result['structure']['captions_detected']}` (thủ công: `{result['structure']['manual_captions']}`) | Cross-refs=`{result['structure']['live_cross_refs']}` sống / `{result['structure']['unlinked_cross_refs']}` chưa link | Dynamic TOF=`{result['structure']['dynamic_tof_labels']}`",
        f"- **Tổng hợp lỗi:** `{result['summary']['errors']}` LỖI BẮT BUỘC | `{result['summary']['warnings']}` CẢNH BÁO | `{result['summary']['infos']}` GHI CHÚ",
        "",
    ]
    if result.get("pdf_pages"):
        pp = result["pdf_pages"]
        lines.append("## Thống kê số trang từ PDF")
        lines.append(f"- Tổng trang PDF: **{pp.get('pdf_total_pages')}** | Nội dung chính: **{pp.get('main_body_pages')} trang** (quy định: 50–70 trang)")
        for k, v in pp.get("section_page_counts", {}).items():
            lines.append(f"  - {k}: {v} trang")
        lines.append("")

    if not result["findings"]:
        lines.append("Không phát hiện lỗi định dạng tự động nào so với Phụ lục V HVQY.")
    else:
        lines.append("## Chi tiết phát hiện")
        for f in result["findings"]:
            loc = f" *({f['location']})*" if f["location"] else ""
            lines.append(f"- **[{f['severity']}] {f['rule']}**{loc}: {f['message']}")
    return "\n".join(lines)


def inspect_tables(doc: Document, findings: list[Finding]) -> dict:
    """Audit HVQY table styling and cell content rules (Section 4.3 & 4.5.5)."""
    defaults = get_doc_defaults(doc)
    body_children = list(doc.element.body)
    tbl_map = {t._tbl: t for t in doc.tables}
    para_map = {p._p: p for p in doc.paragraphs}

    content_tables_checked = 0
    front_tables_checked = 0
    shaded_tables = 0
    bold_data_tables = 0

    for idx, elem in enumerate(body_children):
        if elem.tag.split("}")[-1] != "tbl":
            continue
        tbl = tbl_map.get(elem)
        if tbl is None or len(tbl.rows) < 2:
            continue

        prev_caption = ""
        for back in range(idx - 1, max(-1, idx - 4), -1):
            pe = body_children[back]
            if pe.tag.split("}")[-1] == "p":
                p_prev = para_map.get(pe)
                if p_prev and p_prev.text.strip():
                    prev_caption = p_prev.text.strip()
                    break

        prev_nk = norm_key(prev_caption)
        hdr_nk = norm_key(" ".join(c.text for c in tbl.rows[0].cells))

        is_front_list = (
            ("viet tat" in hdr_nk and "day du" in hdr_nk)
            or (len(tbl.columns) == 3 and norm_key(tbl.rows[0].cells[0].text) in ("bang", "hinh", "bieu do", "so do") and "trang" in hdr_nk)
        )
        is_content_table = bool(re.match(r"^bang\s+\d+\.\d+", prev_nk))

        if is_front_list:
            front_tables_checked += 1
            has_bottom_rule = False
            for c in tbl.rows[-1].cells:
                tc_pr = c._tc.find(qn("w:tcPr"))
                if tc_pr is not None:
                    tb = tc_pr.find(qn("w:tcBorders"))
                    if tb is not None:
                        bt = tb.find(qn("w:bottom"))
                        if bt is not None and bt.get(qn("w:val")) not in (None, "none", "nil"):
                            has_bottom_rule = True
            if has_bottom_rule:
                findings.append(
                    Finding(
                        "WARNING",
                        "4.3 & 4.5.5 Bảng danh mục đầu luận văn",
                        f"Bảng danh mục ('{prev_caption[:55]}') có đường kẻ ngang ở hàng cuối; mẫu HVQY chỉ kẻ 2 đường ngang bao quanh dòng tiêu đề cột, không kẻ đường dọc và không kẻ đáy.",
                        prev_caption[:40] or "Bảng danh mục",
                    )
                )
            continue

        if not is_content_table:
            continue

        content_tables_checked += 1
        loc = prev_caption[:55]

        has_shading = False
        for row in tbl.rows:
            for cell in row.cells:
                tc_pr = cell._tc.find(qn("w:tcPr"))
                if tc_pr is not None:
                    shd = tc_pr.find(qn("w:shd"))
                    if shd is not None:
                        fill = (shd.get(qn("w:fill")) or "").strip().upper()
                        if fill and fill not in ("AUTO", "FFFFFF"):
                            has_shading = True
                            break
            if has_shading:
                break
        if has_shading:
            shaded_tables += 1
            findings.append(
                Finding(
                    "WARNING",
                    "4.3 Màu nền bảng",
                    f"'{loc}' đang tô màu nền cho ô/hàng tiêu đề; quy chuẩn bảng HVQY dùng nền trắng, chữ đen, không tô màu nền.",
                    loc,
                )
            )

        hdr_trpr = tbl.rows[0]._tr.find(qn("w:trPr"))
        has_tbl_header = hdr_trpr is not None and hdr_trpr.find(qn("w:tblHeader")) is not None
        if len(tbl.rows) >= 4 and not has_tbl_header:
            findings.append(
                Finding(
                    "INFO",
                    "4.3 Lặp hàng tiêu đề bảng",
                    f"'{loc}' có {len(tbl.rows)} hàng nhưng chưa bật lặp hàng tiêu đề (Repeat Header Rows / w:tblHeader) khi tràn trang.",
                    loc,
                )
            )

        bold_data_rows = 0
        non_tnr_in_tbl = set()
        out_of_range_sizes = set()
        for r_idx, row in enumerate(tbl.rows):
            row_txt_nk = norm_key(" ".join(c.text for c in row.cells))
            is_summary_row = bool(re.match(r"^(?:tong|tong so|tong cong|cong)\b", row_txt_nk))
            row_has_full_bold_cell = False
            for cell in row.cells:
                for p in cell.paragraphs:
                    st_info = resolve_style_chain(p.style, defaults)
                    runs = [r for r in p.runs if r.text.strip()]
                    if not runs:
                        continue
                    for r in runs:
                        rf = r.font.name or st_info["font"] or "Unknown"
                        if rf.lower() != "times new roman":
                            non_tnr_in_tbl.add(rf)
                        rs = round(r.font.size.pt, 1) if r.font.size is not None else st_info["size_pt"]
                        if rs is not None and (rs < 12.0 or rs > 14.0):
                            out_of_range_sizes.add(rs)
                    if r_idx >= 1 and not is_summary_row:
                        if all(bool(r.bold if r.bold is not None else st_info["bold"]) for r in runs) and sum(len(r.text.strip()) for r in runs) >= 8:
                            row_has_full_bold_cell = True
            if row_has_full_bold_cell:
                bold_data_rows += 1

        if bold_data_rows >= 2:
            bold_data_tables += 1
            findings.append(
                Finding(
                    "WARNING",
                    "4.3 Nội dung trong bảng",
                    f"'{loc}' có {bold_data_rows} hàng dữ liệu in đậm cả khối chữ (ví dụ cột 1); chuẩn HVQY chỉ in đậm hàng tiêu đề cột (và dòng Tổng cộng nếu có), nội dung dữ liệu in thường.",
                    loc,
                )
            )
        if non_tnr_in_tbl:
            findings.append(
                Finding(
                    "ERROR",
                    "4.3 Phông chữ trong bảng",
                    f"'{loc}' có phông chữ khác Times New Roman: {sorted(non_tnr_in_tbl)}.",
                    loc,
                )
            )
        if out_of_range_sizes:
            findings.append(
                Finding(
                    "WARNING",
                    "4.3 Cỡ chữ trong bảng",
                    f"'{loc}' chứa cỡ chữ ngoài khoảng chuẩn 12–14 pt: {sorted(out_of_range_sizes)} pt (ưu tiên 14 pt; bảng ≥ 5 cột cho phép 12–13 pt).",
                    loc,
                )
            )

    return {
        "content_tables_checked": content_tables_checked,
        "front_list_tables_checked": front_tables_checked,
        "shaded_tables": shaded_tables,
        "bold_data_tables": bold_data_tables,
    }


def audit_docx(docx_path: Path, pdf_path: Optional[Path] = None) -> dict:
    doc = Document(str(docx_path))
    findings: list[Finding] = []
    style_info = inspect_styles_and_theme(doc, findings)
    sec_info = inspect_sections(doc, findings)
    struct_info = inspect_typography_and_structure(doc, findings)
    tbl_info = inspect_tables(doc, findings)
    pdf_info = inspect_pdf_pages(pdf_path, findings) if pdf_path else {}

    summary = {
        "errors": sum(1 for f in findings if f.severity == "ERROR"),
        "warnings": sum(1 for f in findings if f.severity == "WARNING"),
        "infos": sum(1 for f in findings if f.severity == "INFO"),
    }
    return {
        "file": str(docx_path),
        "summary": summary,
        "styles_theme": style_info,
        "page_setup": sec_info,
        "structure": struct_info,
        "tables": tbl_info,
        "pdf_pages": pdf_info,
        "findings": [asdict(f) for f in findings],
    }


def parse_args(argv: Optional[Iterable[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Thẩm định tệp .docx luận văn BSNT theo Phụ lục V Học viện Quân y.")
    parser.add_argument("docx_file", help="Đường dẫn tệp .docx cần kiểm tra")
    parser.add_argument("--pdf", help="Đường dẫn tệp .pdf xuất từ bản thảo để đếm chính xác số trang từng chương")
    parser.add_argument("--json", action="store_true", help="Xuất kết quả dạng JSON")
    return parser.parse_args(argv)


def main(argv: Optional[Iterable[str]] = None) -> int:
    args = parse_args(argv)
    docx_path = Path(args.docx_file)
    if not docx_path.exists():
        print(f"Lỗi: Không tìm thấy tệp {docx_path}", file=sys.stderr)
        return 2
    pdf_path = Path(args.pdf) if args.pdf else None
    result = audit_docx(docx_path, pdf_path=pdf_path)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render_markdown_report(result))
    return 1 if result["summary"]["errors"] > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
