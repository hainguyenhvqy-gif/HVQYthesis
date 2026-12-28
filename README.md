# hvqythesis — Skill chuẩn hóa Luận văn & Đề cương theo quy định Học viện Quân y

Skill dành cho AI Agent (Antigravity, Claude Code, Codex, Gemini CLI...) hỗ trợ **soạn thảo, khởi tạo tệp Word (`.docx`) chuẩn, thẩm định hình thức, kiểm tra trích dẫn/Tài liệu tham khảo** và **kiểm tra bố cục trực tiếp trên Microsoft Word** theo **Phụ lục V (Hình thức luận văn BSNT)** và **Phụ lục IV (Đơn đăng ký dự thi BSNT)** ban hành kèm Quyết định ngày 08/8/2016 của Giám đốc Học viện Quân y.

## Tính năng chính

- **Khóa font Theme & 15 Word Styles chuẩn HVQY (`Zero Theme Drift`):**
  - Đồng bộ `theme1.xml`, `docDefaults` và 100% Style (`Normal`, `Heading 1`–`4`, `HVQY_PhanChinh`, `Caption`, `HVQY_TenHinh`, `HVQY_Nguon`, `HVQY_GachDauDong`, `HVQY_NoiDungBang`, `HVQY_TLTK`, `TOC 1`–`3`, `Table of Figures`, `Header`) về **Times New Roman 14 pt**, chữ đen `#000000`, dãn dòng `1,5 lines`.
- **Đánh số Multilevel List, Caption, Danh mục & Liên kết chéo tự động:**
  - Gắn Multilevel List 4 cấp cho `Heading 1`–`4` (`Chương 1.` → `1.1.` → `1.1.1.` → `1.1.1.1.`).
  - Tự động sinh Caption gốc Word (`STYLEREF 1 \s` + `SEQ Bảng / Biểu_đồ / Hình / Sơ_đồ`), 4 Danh mục tự động (`Table of Figures`) và **Cross-reference (`REF _Ref... \h \* CHARFORMAT`)** đồng bộ toàn văn bản.
- **Công thức toán học Word Equation (OMML) & Sơ đồ nghiên cứu Word Shapes:**
  - Tạo công thức toán học gốc `Cambria Math 14 pt` chỉnh sửa được trực tiếp trong Word (phân số xếp tầng, căn bậc hai, đánh số phương trình sát lề phải).
  - Tạo sơ đồ nghiên cứu đen–trắng bằng Word DrawingML vuông góc 90° chỉnh sửa trực tiếp (không chèn ảnh tĩnh).
- **Kiểm định tự động toàn diện (`audit_docx.py`, `check_citations.py`, `scan_word_layout.ps1`):**
  - Kiểm tra khổ A4, lề `3,0 / 3,0 / 3,5 / 2,0 cm`, số trang giữa đầu trang, rò rỉ Theme/Style, bảng biểu (nền trắng, không bôi đậm cột dữ liệu), in đậm rải rác trong văn xuôi, 7 quy tắc viết tắt chuẩn y khoa, liên kết chéo chưa gắn trường `REF`, trích dẫn `[1], [2]` đối khớp 1–1 và quét dòng cuối đoạn bị cụt 1–2 chữ (bảo toàn trường trích dẫn EndNote sống).
- **Biên tập y học Anh–Việt** theo [72 quy tắc](./references/quy-tac-bien-tap-y-hoc-en-vi.md) về văn phong, diễn giải số liệu, giới hạn suy luận và đối chiếu bản dịch.

## Cấu trúc thư mục

```text
hvqythesis/
├── SKILL.md                           # Tệp hướng dẫn kích hoạt và quy trình của skill
├── README.md                          # Tài liệu cài đặt & sử dụng
├── .gitignore
├── references/
│   ├── quy-dinh-trinh-bay.md          # Quy chuẩn hình thức, Styles, bảng, sơ đồ, công thức, viết tắt
│   ├── quy-dinh-trich-dan-tltk.md     # Quy định trích dẫn & 7 định dạng TLTK (a -> g)
│   ├── mau-cac-trang-dau.md           # Mẫu bìa, phụ bìa, gáy, lời cam đoan, mục lục, danh mục
│   ├── phu-luc-iv-don-du-thi.md       # Mẫu Đơn xin đăng ký dự thi BSNT
│   └── quy-tac-bien-tap-y-hoc-en-vi.md # 72 quy tắc biên tập y học Anh–Việt
└── scripts/
    ├── generate_template.py           # Tạo tệp mẫu luận văn .docx chuẩn HVQY (PA1/PA2)
    ├── audit_docx.py                  # Thẩm định hình thức .docx (+ tùy chọn --pdf)
    ├── check_citations.py             # Kiểm tra trích dẫn & đối khớp 1-1 TLTK
    └── scan_word_layout.ps1           # Cập nhật trường an toàn (giữ EndNote) & quét dòng cụt trên Word (Windows)
```

## Yêu cầu cài đặt

- **Python ≥ 3.10** và thư viện `python-docx` (cài thêm `pypdf` nếu cần đếm trang trên PDF):
  ```bash
  pip install python-docx pypdf
  ```
- **Microsoft Word (Windows):** tùy chọn, chỉ cần khi chạy `scripts/scan_word_layout.ps1` để cập nhật Mục lục/Danh mục tự động và quét dòng cụt theo phân trang thực tế.

## Cài đặt vào Antigravity

Sao chép thư mục chứa `SKILL.md` vào thư mục skills và đặt tên thư mục là `hvqythesis`.

- **Windows:** `%USERPROFILE%\.gemini\config\skills\hvqythesis`
- **macOS / Linux:** `~/.gemini/config/skills/hvqythesis`

Sau khi sao chép, khởi động lại hoặc mở hội thoại mới là Antigravity tự động nhận skill `hvqythesis`.

## Ví dụ chạy nhanh dòng lệnh

```powershell
# 1. Tạo khung luận văn chuẩn HVQY (Phương án 1 - 4 chương, có trang gáy)
python scripts/generate_template.py -o "Luan_van_mau_HVQY.docx" --option 1 --declaration 1 --year 2026 --include-spine

# 2. Thẩm định hình thức tệp Word
python scripts/audit_docx.py "Luan_van_cua_ban.docx"

# 3. Kiểm tra trích dẫn & danh mục Tài liệu tham khảo
python scripts/check_citations.py "Luan_van_cua_ban.docx"

# 4. Cập nhật Mục lục/Danh mục (bảo toàn EndNote) & quét dòng cuối đoạn cụt 1-2 chữ trên Word
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/scan_word_layout.ps1 -DocxPath "Luan_van_cua_ban.docx" -UpdateFields
```
