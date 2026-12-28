#!/usr/bin/env python3
"""Audit in-text citations and reference list in a .docx, .md, or .txt thesis
against HVQY BSNT Regulation Section 4.4 (Phu luc V, Decision 08/8/2016).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Optional

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


@dataclass
class Finding:
    severity: str  # ERROR | WARNING | INFO
    rule: str
    message: str
    location: str = ""


TITLE_RANK_PATTERNS = [
    r"\b(?:GS|PGS|TS|ThS|BS|BSCK\s*I{1,2}|CK\s*I{1,2}|CN|DS|KTV)\.?\s",
    r"\b(?:Giáo sư|Phó giáo sư|Tiến sĩ|Thạc sĩ|Bác sĩ)\b",
    r"\b(?:Đại tá|Thượng tá|Trung tá|Thiếu tá|Thiếu tướng|Trung tướng|Thượng tướng|Đại tướng)\b",
    r"\b(?:Prof|Dr)\.\s+[A-Z]",
]

SECONDARY_PATTERNS = [
    r"\btrích\s+dẫn\s+(?:bởi|từ|trong|theo)\b",
    r"\bdẫn\s+theo\b",
    r"\bcited\s+(?:in|by)\b",
    r"\bquoted\s+(?:in|by)\b",
]


def norm_key(text: str) -> str:
    text = text.replace("Đ", "D").replace("đ", "d")
    decomposed = unicodedata.normalize("NFD", text)
    stripped = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    return re.sub(r"\s+", " ", stripped).strip().lower()


def load_paragraphs(path: Path) -> list[dict]:
    """Return list of {'text': str, 'has_italic': Optional[bool], 'is_toc': bool, 'is_auto_numbered': bool}."""
    suffix = path.suffix.lower()
    if suffix == ".docx":
        from docx import Document
        from docx.oxml.ns import qn

        doc = Document(str(path))
        items = []
        for p in doc.paragraphs:
            t = p.text.strip()
            if not t:
                continue
            has_italic = any(bool(r.italic) and bool(r.text.strip()) for r in p.runs)
            st_name = (p.style.name or "").lower() if p.style else ""
            is_toc = st_name.startswith("toc") or bool(re.search(r"\.{4,}\s*(?:\d+|\.{2,})\s*$", t))
            ppr = p._p.find(qn("w:pPr"))
            is_auto_num = (ppr is not None and ppr.find(qn("w:numPr")) is not None)
            items.append({"text": t, "has_italic": has_italic, "is_toc": is_toc, "is_auto_numbered": is_auto_num})
        return items
    text = path.read_text(encoding="utf-8", errors="replace")
    return [
        {
            "text": line.strip(),
            "has_italic": ("*" in line or "_" in line),
            "is_toc": bool(re.search(r"\.{4,}\s*(?:\d+|\.{2,})\s*$", line.strip())),
            "is_auto_numbered": False,
        }
        for line in text.splitlines()
        if line.strip()
    ]


def detect_section(text: str, current: str) -> str:
    cleaned = re.sub(r"^[#*\s]+", "", text).strip()
    nk = norm_key(cleaned)
    if len(cleaned) > 110 or cleaned.endswith("."):
        return current
    if re.match(r"^(?:dat van de|mo dau(?:\s*\(dat van de\))?)\s*:?$", nk):
        return "dat_van_de"
    if re.match(r"^chuong\s*1\s*[\.:]", nk) or nk in ("tong quan", "tong quan tai lieu"):
        return "tong_quan"
    if re.match(r"^chuong\s*2\s*[\.:]", nk) or nk == "doi tuong va phuong phap nghien cuu":
        return "phuong_phap"
    if re.match(r"^chuong\s*3\s*[\.:]", nk):
        if "ban luan" in nk:
            return "ket_qua_ban_luan"
        return "ket_qua"
    if re.match(r"^chuong\s*4\s*[\.:]", nk) or nk == "ban luan":
        return "ban_luan"
    if re.match(r"^ket luan\s*:?$", nk):
        return "ket_luan"
    if re.match(r"^kien nghi(?:\s+ve\s+viec\s+ung\s+dung.*)?\s*:?$", nk):
        return "kien_nghi"
    if re.match(r"^tai lieu tham khao\s*:?$", nk):
        return "tltk"
    if re.match(r"^phu luc(?:\s+\d+.*)?$", nk):
        return "phu_luc"
    return current


def extract_citations_from_paragraph(text: str, section: str, idx: int, findings: list[Finding]) -> list[int]:
    """Extract citation numbers and flag HVQY Section 4.4.3 syntax violations."""
    found_nums: list[int] = []

    # 1. Flag combined brackets like [19, 25], [19-21], [19; 25], [19–21]
    for m in re.finditer(r"\[(\d+\s*[,;\-–—]\s*\d+(?:\s*[,;\-–—]\s*\d+)*)\]", text):
        findings.append(
            Finding(
                "ERROR",
                "4.4.3 Định dạng trích dẫn nhiều tài liệu",
                f"Trích dẫn gộp '[{m.group(1)}]' sai quy định; phải tách từng ngoặc vuông độc lập, tăng dần, có dấu phẩy và khoảng trắng (ví dụ [19], [25], [41]).",
                f"Đoạn #{idx} ({section})",
            )
        )
        for num_s in re.findall(r"\d+", m.group(1)):
            found_nums.append(int(num_s))

    # 2. Flag adjacent brackets missing comma or space: [19][25] or [19],[25]
    for m in re.finditer(r"(\[\d+\](?:\s*,\s*|\s*)\[\d+\](?:(?:\s*,\s*|\s*)\[\d+\])*)", text):
        cluster = m.group(1)
        if re.search(r"\]\s*\[", cluster) or re.search(r"\],\[", cluster):
            findings.append(
                Finding(
                    "ERROR",
                    "4.4.3 Dấu ngăn cách trích dẫn",
                    f"Cụm trích dẫn '{cluster}' thiếu dấu phẩy hoặc khoảng trắng; chuẩn HVQY: '[19], [25]'.",
                    f"Đoạn #{idx} ({section})",
                )
            )
        nums = [int(n) for n in re.findall(r"\[(\d+)\]", cluster)]
        if nums != sorted(nums):
            findings.append(
                Finding(
                    "ERROR",
                    "4.4.3 Thứ tự trích dẫn tăng dần",
                    f"Cụm trích dẫn '{cluster}' chưa xếp theo thứ tự tăng dần.",
                    f"Đoạn #{idx} ({section})",
                )
            )

    # 3. Collect all single [n] citations (exclude huge numbers like years [2024])
    for m in re.finditer(r"\[(\d{1,3})\]", text):
        n = int(m.group(1))
        if n > 0:
            found_nums.append(n)

    return found_nums


def check_citations(path: Path) -> dict:
    paragraphs = load_paragraphs(path)
    findings: list[Finding] = []

    current_section = "front_matter"
    first_appearance: list[int] = []
    seen_cited: set[int] = set()
    forbidden_hits: list[dict] = []
    secondary_count = 0

    ref_entries: dict[int, dict] = {}
    ref_order: list[int] = []
    auto_ref_counter = 0
    lang_split_detected = False
    limited_type_counts = {"luan_van_luan_an": 0, "website": 0, "sach_giao_khoa": 0}

    for idx, item in enumerate(paragraphs, start=1):
        text = item["text"]
        if item.get("is_toc"):
            continue
        new_sec = detect_section(text, current_section)
        if new_sec != current_section:
            current_section = new_sec
            continue

        # Skip guidance brackets like [Sắp xếp theo...]
        if text.startswith("[") and text.endswith("]") and len(text) > 15:
            continue

        if current_section in ("dat_van_de", "tong_quan", "phuong_phap", "ket_qua", "ket_qua_ban_luan", "ban_luan", "ket_luan", "kien_nghi"):
            nums = extract_citations_from_paragraph(text, current_section, idx, findings)

            # Check forbidden sections (4.4.3)
            if nums and current_section in ("ket_qua", "ket_luan", "kien_nghi"):
                sec_vn = {"ket_qua": "Kết quả nghiên cứu", "ket_luan": "Kết luận", "kien_nghi": "Kiến nghị"}[current_section]
                forbidden_hits.append({"section": sec_vn, "citations": sorted(set(nums)), "snippet": text[:100]})
                findings.append(
                    Finding(
                        "ERROR",
                        "4.4.3 Vùng cấm trích dẫn",
                        f"Phát hiện trích dẫn {sorted(set(nums))} trong phần '{sec_vn}' (quy định cấm dùng TLTK trong Kết quả nghiên cứu, Kết luận, Kiến nghị).",
                        f"Đoạn #{idx}",
                    )
                )

            for n in nums:
                if n not in seen_cited:
                    seen_cited.add(n)
                    first_appearance.append(n)

            # Secondary citation cues
            if any(re.search(pat, text, re.IGNORECASE) for pat in SECONDARY_PATTERNS):
                secondary_count += 1

        elif current_section == "tltk":
            nk = norm_key(text)
            if len(text) < 40 and re.match(r"^(?:[ivx]+\.\s*)?(?:tieng viet|tieng anh|tieng nuoc ngoai|vietnamese|english)\b", nk):
                lang_split_detected = True
                findings.append(
                    Finding(
                        "ERROR",
                        "4.4.4 Không phân biệt ngôn ngữ",
                        f"Phát hiện tiêu mục phân chia ngôn ngữ '{text}' trong TLTK; quy định HVQY sắp xếp theo trình tự xuất hiện, KHÔNG phân biệt ngôn ngữ.",
                        f"Đoạn #{idx}",
                    )
                )
                continue

            m_ref = re.match(r"^(?:\[(\d+)\]|(\d+)\.)\s+(.+)$", text)
            rnum: Optional[int] = None
            rbody: str = ""
            if m_ref:
                rnum = int(m_ref.group(1) or m_ref.group(2))
                rbody = m_ref.group(3).strip()
                auto_ref_counter = rnum
            elif item.get("is_auto_numbered"):
                auto_ref_counter += 1
                rnum = auto_ref_counter
                rbody = text

            if rnum is not None:
                ref_order.append(rnum)
                if rnum in ref_entries:
                    findings.append(Finding("ERROR", "4.4.4 Trùng số TLTK", f"Số thứ tự TLTK [{rnum}] bị lặp lại.", f"TLTK #{rnum}"))
                ref_entries[rnum] = {"text": rbody, "has_italic": item["has_italic"]}

                # Check academic titles/ranks (4.4.3)
                for pat in TITLE_RANK_PATTERNS:
                    m_tr = re.search(pat, rbody)
                    if m_tr:
                        findings.append(
                            Finding(
                                "ERROR",
                                "4.4.3 Không ghi học hàm/học vị/cấp bậc",
                                f"TLTK #{rnum} có chứa danh xưng/cấp bậc '{m_tr.group(0).strip()}': '{rbody[:80]}'",
                                f"TLTK #{rnum}",
                            )
                        )
                        break

                # Check year in parentheses (YYYY)
                if not re.search(r"\((?:19|20)\d{2}[a-z]?\)", rbody):
                    findings.append(
                        Finding(
                            "WARNING",
                            "4.4.4 Năm xuất bản",
                            f"TLTK #{rnum} chưa thấy năm xuất bản đặt trong ngoặc đơn (YYYY): '{rbody[:80]}'",
                            f"TLTK #{rnum}",
                        )
                    )

                # Check italic formatting (journal/book/thesis/proceedings title must be italic)
                if item["has_italic"] is False:
                    findings.append(
                        Finding(
                            "WARNING",
                            "4.4.4 Chữ in nghiêng TLTK",
                            f"TLTK #{rnum} không có phần in nghiêng (tên tạp chí, tên sách, tên luận văn hoặc tên kỷ yếu phải in nghiêng).",
                            f"TLTK #{rnum}",
                        )
                    )

                # Check ending period
                if not rbody.endswith("."):
                    findings.append(
                        Finding(
                            "WARNING",
                            "4.4.4 Dấu kết thúc TLTK",
                            f"TLTK #{rnum} chưa kết thúc bằng dấu chấm '.'.",
                            f"TLTK #{rnum}",
                        )
                    )

                # Track discouraged source types (thesis, website, textbook)
                rnk = norm_key(rbody)
                if "luan van" in rnk or "luan an" in rnk or "khoa luan" in rnk:
                    limited_type_counts["luan_van_luan_an"] += 1
                if "http://" in rnk or "https://" in rnk or "www." in rnk:
                    limited_type_counts["website"] += 1
                if "giao trinh" in rnk or "sach giao khoa" in rnk or "bai giang" in rnk:
                    limited_type_counts["sach_giao_khoa"] += 1

    # Check sequential first-appearance order (1, 2, 3, ...)
    expected_seq = list(range(1, len(first_appearance) + 1))
    if first_appearance and first_appearance != expected_seq:
        first_mismatch = next(((i + 1, v) for i, v in enumerate(first_appearance) if v != i + 1), None)
        findings.append(
            Finding(
                "ERROR",
                "4.4.3 Thứ tự xuất hiện",
                f"Số trích dẫn không tăng tuần tự theo thứ tự xuất hiện lần đầu (lệch đầu tiên tại vị trí #{first_mismatch[0]}: gặp [{first_mismatch[1]}] thay vì [{first_mismatch[0]}]).",
                "Toàn văn",
            )
        )

    # Two-way 1-1 cross-check
    cited_set = set(first_appearance)
    listed_set = set(ref_entries.keys())
    missing_in_list = sorted(cited_set - listed_set)
    uncited_in_body = sorted(listed_set - cited_set)

    if missing_in_list:
        findings.append(
            Finding(
                "ERROR",
                "4.4.3 Đối khớp 1-1",
                f"Có {len(missing_in_list)} tài liệu trích dẫn trong bài nhưng THIẾU trong Danh mục TLTK: {missing_in_list}.",
                "Tài liệu tham khảo",
            )
        )
    if uncited_in_body:
        findings.append(
            Finding(
                "ERROR",
                "4.4.3 Đối khớp 1-1",
                f"Có {len(uncited_in_body)} tài liệu liệt kê trong Danh mục TLTK nhưng KHÔNG được trích dẫn trong bài: {uncited_in_body}.",
                "Tài liệu tham khảo",
            )
        )

    # Check secondary citation ceiling (<= 10%)
    total_refs = max(len(listed_set), len(cited_set))
    if total_refs > 0 and secondary_count > 0:
        sec_pct = round(100.0 * secondary_count / total_refs, 1)
        if sec_pct > 10.0:
            findings.append(
                Finding(
                    "ERROR",
                    "4.4.2 Trích dẫn thứ cấp",
                    f"Phát hiện {secondary_count} dấu hiệu trích dẫn thứ cấp (~{sec_pct}% tổng số TLTK), vượt giới hạn cho phép ≤ 10%.",
                    "Toàn văn",
                )
            )
        else:
            findings.append(
                Finding(
                    "INFO",
                    "4.4.2 Trích dẫn thứ cấp",
                    f"Phát hiện {secondary_count} dấu hiệu trích dẫn thứ cấp (~{sec_pct}% ≤ 10%).",
                    "Toàn văn",
                )
            )

    discouraged_total = sum(limited_type_counts.values())
    if discouraged_total > 0:
        findings.append(
            Finding(
                "INFO",
                "4.4.4 Nguồn cần hạn chế",
                f"Thống kê nguồn quy định khuyên hạn chế dùng: luận văn/luận án={limited_type_counts['luan_van_luan_an']}, website/URL={limited_type_counts['website']}, giáo trình/bài giảng={limited_type_counts['sach_giao_khoa']}.",
                "Tài liệu tham khảo",
            )
        )

    summary = {
        "errors": sum(1 for f in findings if f.severity == "ERROR"),
        "warnings": sum(1 for f in findings if f.severity == "WARNING"),
        "infos": sum(1 for f in findings if f.severity == "INFO"),
    }
    return {
        "file": str(path),
        "summary": summary,
        "stats": {
            "unique_cited_in_body": len(cited_set),
            "listed_in_references": len(listed_set),
            "first_appearance_order": first_appearance,
            "missing_in_reference_list": missing_in_list,
            "uncited_in_body": uncited_in_body,
            "forbidden_section_hits": forbidden_hits,
            "language_split_detected": lang_split_detected,
            "secondary_citation_cues": secondary_count,
            "discouraged_source_counts": limited_type_counts,
        },
        "findings": [asdict(f) for f in findings],
    }


def render_markdown(result: dict) -> str:
    st = result["stats"]
    lines = [
        "# Báo cáo kiểm tra trích dẫn & Tài liệu tham khảo — Chuẩn HVQY (Mục 4.4)",
        f"- **Tệp kiểm tra:** `{result['file']}`",
        f"- **Số TLTK trích dẫn trong bài:** `{st['unique_cited_in_body']}` | **Số mục trong Danh mục TLTK:** `{st['listed_in_references']}`",
        f"- **Tổng hợp:** `{result['summary']['errors']}` LỖI BẮT BUỘC | `{result['summary']['warnings']}` CẢNH BÁO | `{result['summary']['infos']}` GHI CHÚ",
        "",
    ]
    if not result["findings"]:
        lines.append("Không phát hiện lỗi trích dẫn hoặc danh mục TLTK nào so với Mục 4.4 Phụ lục V HVQY.")
    else:
        lines.append("## Chi tiết phát hiện")
        for f in result["findings"]:
            loc = f" *({f['location']})*" if f["location"] else ""
            lines.append(f"- **[{f['severity']}] {f['rule']}**{loc}: {f['message']}")
    return "\n".join(lines)


def parse_args(argv: Optional[Iterable[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Kiểm tra trích dẫn và Danh mục TLTK theo Mục 4.4 Phụ lục V Học viện Quân y.")
    parser.add_argument("input_file", help="Đường dẫn tệp .docx, .md hoặc .txt cần kiểm tra")
    parser.add_argument("--json", action="store_true", help="Xuất kết quả dạng JSON")
    return parser.parse_args(argv)


def main(argv: Optional[Iterable[str]] = None) -> int:
    args = parse_args(argv)
    path = Path(args.input_file)
    if not path.exists():
        print(f"Lỗi: Không tìm thấy tệp {path}", file=sys.stderr)
        return 2
    result = check_citations(path)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(result))
    return 1 if result["summary"]["errors"] > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
