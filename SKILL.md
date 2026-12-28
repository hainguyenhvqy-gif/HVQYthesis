---
name: hvqythesis
description: >-
  Soạn thảo, tạo mẫu Word (.docx), thẩm định hình thức và chuẩn hóa trích dẫn/tài liệu
  tham khảo cho Luận văn Bác sĩ Nội trú (BSNT) theo đúng Phụ lục V ban hành kèm Quyết định
  ngày 08/8/2016 của Giám đốc Học viện Quân y (HVQY). Kích hoạt khi người dùng yêu cầu tạo
  khung/mẫu luận văn HVQY, kiểm tra lỗi trình bày (.docx/.pdf/.md), rà soát bố cục chương,
  số trang, lề, phông chữ, bảng biểu, danh mục viết tắt, trang bìa/phụ bìa/gáy/lời cam đoan,
  chuẩn hóa danh mục TLTK chuẩn HVQY, hoặc lập Đơn xin đăng ký dự thi BSNT (Phụ lục IV).
  Hỗ trợ biên tập văn phong khoa học y học và đối chiếu Anh–Việt cho đề cương,
  luận văn và bài báo y học.
---

# Quy chuẩn Hình thức Luận văn Bác sĩ Nội trú — Học viện Quân y

Căn cứ **Phụ lục V — Hình thức luận văn** (và **Phụ lục IV — Đơn xin đăng ký dự thi BSNT**), ban hành kèm theo Quyết định số `.../QĐ-HVQY` ngày 08/8/2016 của Giám đốc Học viện Quân y.

Đọc các tài liệu chi tiết trong `references/` khi cần tra cứu quy tắc nguyên văn hoặc mẫu trình bày:
- [Quy định trình bày, bố cục, bảng biểu, viết tắt](./references/quy-dinh-trinh-bay.md)
- [Quy định trích dẫn và 7 định dạng Tài liệu tham khảo (a → g)](./references/quy-dinh-trich-dan-tltk.md)
- [Mẫu trang bìa, phụ bìa, gáy, lời cam đoan, mục lục, danh mục](./references/mau-cac-trang-dau.md)
- [Phụ lục IV — Đơn xin đăng ký dự thi BSNT HVQY](./references/phu-luc-iv-don-du-thi.md)
- [72 quy tắc biên tập y học Anh–Việt](./references/quy-tac-bien-tap-y-hoc-en-vi.md) dùng khi soạn hoặc rà nội dung theo Quy trình 4.

---

## Bảng tóm tắt thông số bắt buộc

| Hạng mục | Quy chuẩn HVQY (Phụ lục V — 2016) |
| :--- | :--- |
| **Khổ giấy & Khối lượng** | Khổ **A4**; nội dung chính khoảng **50–70 trang** *(không tính mục lục, các danh mục, TLTK, phụ lục)* |
| **Đóng bìa** | Bảo vệ tốt nghiệp: **bìa mềm**; nộp thư viện: **bìa cứng xanh lá cây, in nhũ vàng** |
| **Phông, cỡ chữ, Styles & Theme** | **Times New Roman**, cỡ **14 pt**; mật độ chữ bình thường (**không nén/kéo dãn**); dãn dòng **1,5 lines**. **Khóa font Theme (`theme1.xml` + `docDefaults` + toàn bộ `styles.xml`) về `Times New Roman`, xóa sạch `*Theme`/`themeColor` ở cả `Heading 1`–`4` và `Heading*Char`**, thiết lập đủ bộ Style chuẩn (`Normal`, `Heading 1`–`4`, `HVQY_PhanChinh`, `Caption`, `HVQY_TenHinh`, `HVQY_Nguon`, `HVQY_GachDauDong` [`Left 0 cm / First-line 1,0 cm`], `HVQY_NoiDungBang`, `HVQY_TLTK`, `TOC 1`–`3`, `Table of Figures`, `Header`). Bật `widowControl`, đặt **khoảng trắng không ngắt dòng (`\u00A0`)** trước mọi trích dẫn `[n]` và kiểm soát không để dòng cuối đoạn cụt 1–2 chữ/ký tự. **Văn xuôi & gạch đầu dòng dùng chữ đứng in thường 100% — KHÔNG in đậm rải rác từ khóa/số liệu giữa câu hay đầu gạch đầu dòng** |
| **Lề trang** | Trên **3,0 cm** · Dưới **3,0 cm** · Trái **3,5 cm** · Phải **2,0 cm** |
| **Số trang** | Đánh **ở giữa, phía trên đầu mỗi trang giấy** (Header, căn giữa) |
| **Bố cục chương** | **Phương án 1 (4 chương):** Đặt vấn đề (2–3 tr) → Ch.1 Tổng quan (15–20 tr) → Ch.2 ĐT&PPNC (10–15 tr) → Ch.3 Kết quả (20–25 tr) → Ch.4 Bàn luận (15–20 tr) → Kết luận (1–3 tr) → Kiến nghị → TLTK → Phụ lục.<br>**Phương án 2 (3 chương):** gộp Ch.3 Kết quả nghiên cứu và bàn luận (30–40 tr). |
| **Tiểu mục & Multilevel List** | Gắn **Multilevel List tự động 4 cấp** vào `Heading 1` (`Chương 1.`), `Heading 2` (`1.1.`), `Heading 3` (`1.1.1.`), `Heading 4` (`1.1.1.1.`), tối đa 4 chữ số; dùng style riêng `HVQY_PhanChinh` (`outlineLvl=0`) cho `ĐẶT VẤN ĐỀ`, `KẾT LUẬN`, `KIẾN NGHỊ`, `TLTK`, `PHỤ LỤC`. Tiêu đề mục & đầu đề bảng/sơ đồ ngắn gọn, tự định danh — **không mở ngoặc ghi chú kiểu dàn ý** như `(Mục tiêu 1)`, `(Phương án 1)` |
| **Bảng, hình, biểu đồ, sơ đồ, công thức & Danh mục tự động** | **Caption & Liên kết chéo tự động chuẩn Word:** dùng style `Caption` (Bảng, căn trái, `keep_with_next`) / `HVQY_TenHinh` (Hình/Biểu đồ/Sơ đồ, căn giữa) với trường `{ STYLEREF 1 \s }.{ SEQ <Nhãn> \* ARABIC \s 1 }.` (`SEQ Bảng`, `SEQ Biểu_đồ`, `SEQ Hình`, `SEQ Sơ_đồ`), tự động gắn Bookmark cho **100% đầu đề** và **bắt buộc dùng `Cross-reference` (`{ REF _Ref... \h \* CHARFORMAT }`) ở MỌI chỗ nhắc đến bảng/biểu đồ/hình/sơ đồ trong văn bản (Tổng quan, ĐT&PPNC, Kết quả và Bàn luận — không gõ tay số cứng)**; tự cập nhật 4 Danh mục đầu luận văn qua `{ TOC \h \z \c "Bảng" / "Biểu đồ" / "Hình" / "Sơ đồ" }` (style `Table of Figures` kèm thanh tiêu đề kẻ 2 đường ngang). **Bảng nội dung:** nền trắng, lưới đơn đen (`sz=4`), `tblHeader` + `cantSplit`; chỉ đậm hàng tiêu đề, cỡ **14 pt** (12–13 pt nếu ≥ 5 cột), dãn dòng **1,15–1,2**, số thập phân dấu phẩy `,`. **Sơ đồ nghiên cứu:** dựng bằng **Word Shapes gốc chỉnh sửa được** (không ảnh tĩnh), đen – trắng, **100% đường nối vuông góc 90° đối xứng**, khóa `<w:ind left="0" firstLine="0"/>` trong mọi hộp để chữ căn giữa tuyệt đối. **Công thức toán học:** bắt buộc dựng bằng **Word Equation gốc (OMML `m:oMathPara`, `Cambria Math 14 pt`)** căn giữa + số phương trình `(2.1)` sát lề phải (**không gõ chữ phẳng dùng `/` hay `√(...)`**). Trích nguồn (style `HVQY_Nguon`): `* Nguồn: theo Tác giả (năm) [số]` *(nghiêng, 12 pt)* |
| **Viết tắt** | **KHÔNG viết tắt** ở Tên đề tài, Mục tiêu, Mục lục, Tên chương/mục, Kết luận, Kiến nghị; **tránh viết tắt trong Đặt vấn đề**. Chỉ viết tắt cụm từ lặp lại **≥ 3 lần**; **bắt buộc viết đầy đủ + `(viết tắt)` ở lần xuất hiện đầu tiên trong bài** (dù đã có bảng viết tắt); **đối khớp 1–1 hai chiều** với bảng *Danh mục chữ viết tắt* (xếp **ABC**, 3 cột `TT \| Phần viết tắt \| Phần viết đầy đủ`, kẻ 2 đường ngang quanh tiêu đề, 14 pt) |
| **Trích dẫn trong bài** | Đặt trong ngoặc vuông `[n]` theo **thứ tự xuất hiện**. Nhiều tài liệu tách độc lập, tăng dần, dấu phẩy + khoảng trắng: **`[19], [25], [41]`** *(không gộp `[19-21]` hay `[19, 25]`)*. **CẤM dùng TLTK trong Kết quả nghiên cứu, Kết luận, Kiến nghị.** Trích dẫn thứ cấp **≤ 10%**. Không ghi học hàm/học vị/cấp bậc. |
| **Danh mục TLTK** | Sắp xếp theo **trình tự xuất hiện**, **KHÔNG phân biệt ngôn ngữ**; đối khớp 1–1 với trong bài; giữ nguyên tiếng nước ngoài; hạn chế luận văn, luận án, website, sách giáo khoa. |

---

## Quy trình làm việc

### Quy trình 1: Tạo tệp mẫu luận văn `.docx` chuẩn HVQY

Khi người dùng cần khởi tạo khung luận văn mới chuẩn HVQY, hỏi nhanh các thông tin còn thiếu (phương án bố cục `1` hay `2`, lời cam đoan mẫu `1` hay `2`, họ tên, tên đề tài, chuyên ngành, mã số, người hướng dẫn, năm — hoặc dùng placeholder mặc định nếu người dùng muốn lấy khung ngay), sau đó chạy [generate_template.py](./scripts/generate_template.py):

```powershell
python "<thu_muc_skill>/scripts/generate_template.py" `
  --output "<duong_dan_ra.docx>" `
  --option 1 `
  --declaration 1 `
  --author "HỌ VÀ TÊN HỌC VIÊN" `
  --title "TÊN ĐỀ TÀI LUẬN VĂN" `
  --specialty "Chuyên ngành..." `
  --code "Mã số..." `
  --supervisors "PGS.TS. Nguyễn Văn A" "TS. Trần Thị B" `
  --year "2026" `
  --include-spine
```

Sau khi tạo xong, **luôn kiểm tra lại tệp vừa xuất** bằng `audit_docx.py` và `check_citations.py` trước khi bàn giao.

### Quy trình 2: Thẩm định hình thức một bản thảo luận văn (`.docx`, `.pdf`, `.md`)

1. **Chạy kiểm tra định dạng tự động** bằng [audit_docx.py](./scripts/audit_docx.py) (truyền thêm `--pdf` nếu người dùng có bản xuất PDF để đếm chính xác số trang từng chương và tổng nội dung chính 50–70 trang):
   ```powershell
   python "<thu_muc_skill>/scripts/audit_docx.py" "<luan_van.docx>" --pdf "<luan_van.pdf>"
   ```
2. **Chạy kiểm tra trích dẫn & danh mục TLTK tự động** bằng [check_citations.py](./scripts/check_citations.py):
   ```powershell
   python "<thu_muc_skill>/scripts/check_citations.py" "<luan_van.docx>"
   ```
   *(Hỗ trợ cả `.docx`, `.md`, `.txt`; thêm `--json` khi cần xử lý dữ liệu có cấu trúc.)*
3. **Cập nhật trường tự động an toàn (không đụng EndNote) & quét dòng cuối đoạn bị cụt 1–2 chữ** trên Microsoft Word (chỉ xử lý `.docx`, không xuất PDF) bằng [scan_word_layout.ps1](./scripts/scan_word_layout.ps1):
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File "<thu_muc_skill>/scripts/scan_word_layout.ps1" -DocxPath "<luan_van.docx>" -UpdateFields
   ```
4. **Kiểm tra thủ công các hạng mục ngữ nghĩa mà script không thay thế hoàn toàn được:**
   - Kiểm tra xem có bảng, hình, biểu đồ, công thức lấy từ nguồn khác bị thiếu dòng `* Nguồn: ... [số]` hay không (vi phạm quy định này khiến luận văn **không được duyệt bảo vệ**).
   - Kiểm tra đúng định dạng chi tiết của từng loại TLTK (a → g) theo [quy-dinh-trich-dan-tltk.md](./references/quy-dinh-trich-dan-tltk.md):
     - Bài báo: > 3 tác giả ghi **3 tác giả đầu** + `và cs.` / `et al.`; tạp chí viết tắt thống nhất theo PubMed hoặc viết đầy đủ thống nhất.
     - Sách / Chương sách: 2 tác giả nối bằng `và` / `and`; ≥ 3 tác giả ghi **tác giả thứ nhất** + `cộng sự` / `et al.`.
   - Kiểm tra trang bìa, phụ bìa, lời cam đoan, gáy luận văn theo [mau-cac-trang-dau.md](./references/mau-cac-trang-dau.md).
5. **Trình bày báo cáo thẩm định** phân nhóm rõ theo mức độ: **Lỗi bắt buộc phải sửa (ERROR)** → **Cảnh báo cần rà soát (WARNING)** → **Gợi ý hoàn thiện**, kèm vị trí cụ thể và cách sửa.

### Quy trình 3: Chuẩn hóa trích dẫn và biên soạn Danh mục TLTK chuẩn HVQY

Khi người dùng gửi danh sách bài báo/sách/BibTeX hoặc một chương bản thảo cần chuẩn hóa TLTK:
1. Đọc kỹ [quy-dinh-trich-dan-tltk.md](./references/quy-dinh-trich-dan-tltk.md) để áp đúng mẫu cho từng loại nguồn (a: bài báo, b: sách, c: chương sách, d: luận văn/luận án, đ: kỷ yếu hội nghị, e: giáo trình/tài liệu nội bộ, g: nguồn internet).
2. Đánh lại số thứ tự toàn bộ trích dẫn từ `1` theo đúng **trình tự xuất hiện lần đầu trong bài**, **không tách tiếng Việt/tiếng nước ngoài**.
3. Chuyển toàn bộ cụm trích dẫn gộp (`[1-3]`, `[1, 2]`, `(1,2)`) thành chuẩn HVQY (`[1], [2], [3]`).
4. Loại bỏ mọi học hàm, học vị, cấp bậc, chức vụ khỏi thông tin tác giả.
5. Chạy `check_citations.py` trên tệp đầu ra để xác nhận 0 lỗi bắt buộc và khớp 1–1 hai chiều.

### Quy trình 4. Biên tập văn phong khoa học y học Anh–Việt

Áp dụng khi người dùng yêu cầu soạn, biên tập văn phong hoặc đối chiếu bản dịch đề cương, luận văn hay bài báo y học. Đọc [72 quy tắc biên tập y học Anh–Việt](./references/quy-tac-bien-tap-y-hoc-en-vi.md) theo nhóm liên quan. Tra A–F cho văn phong, G–H cho từng ngôn ngữ và I–L cho số liệu, suy luận, xét nghiệm, dự báo, nguồn và dịch thuật. Dùng các bảng tra để tìm chỗ cần đọc kỹ trong ngữ cảnh.

1. Ghi lại dữ kiện phải giữ trước khi sửa. Đối chiếu thiết kế, quần thể, đơn vị phân tích, mẫu số, nhóm tham chiếu, thời điểm, kết cục, số liệu, đơn vị đo, mức độ bất định và phạm vi phủ định với bản thảo và các nguồn được cung cấp.
2. Chọn **Lược**, **Sửa**, **Giữ** hoặc **Xác minh** cho từng chỗ. Lược phần thừa nếu ý khoa học còn nguyên. Sửa cách diễn đạt khi đã rõ ý. Giữ thuật ngữ chuyên môn, điều kiện giới hạn và giọng tác giả. Nếu thay đổi có thể làm sai số liệu, nguồn hoặc mức độ khẳng định, giữ câu đang chờ xác minh trong bản làm việc và ghi rõ câu hỏi. Chỉ nhận xét những gì có thể kiểm tra từ tài liệu hiện có.
3. Đọc lại mạch lập luận, nhất là tóm tắt và kết luận. Đối chiếu cách diễn đạt về liên quan, nhân quả, dự báo và chẩn đoán với thiết kế và kết quả. Với bản song ngữ, so từng mệnh đề và kiểm tra độ khớp giữa thân bài, bảng, hình và chú thích. Chú ý dấu thập phân, ngưỡng, hiện mắc và mới mắc.
4. Giữ quy cách, trích dẫn và trường Word theo yêu cầu của tài liệu. Với đề cương và luận văn HVQY, áp dụng quy định trình bày và trích dẫn của skill. Với bài gửi tạp chí, theo hướng dẫn của tạp chí và kiểm tra yêu cầu khai báo AI khi có áp dụng. Số liệu ví dụ, chú thích biên tập và danh mục nguồn trong bộ quy tắc chỉ phục vụ tra cứu.
5. Trả bản chỉnh theo phạm vi và định dạng người dùng yêu cầu, kèm các điểm còn chờ xác minh. Khi cần báo cáo chi tiết, ghi vị trí, mã quy tắc, quyết định và lý do. Dùng phiếu kiểm trong tài liệu tham chiếu khi rà toàn bản thảo. Giới hạn nhận xét ở văn phong, nội dung và căn cứ khoa học, tránh suy đoán tác giả có dùng AI.

---

## Lưu ý các lỗi kỹ thuật có sẵn trong bản gốc PDF HVQY 2016

Khi đối chiếu hoặc giải thích cho người dùng, lưu ý 4 chi tiết kỹ thuật trong văn bản gốc năm 2016:
1. **Mẫu gáy luận văn (trang 12):** bản PDF gốc bị lỗi mã font TCVN3 (`.VnTime`), nội dung chuẩn Unicode đã giải mã là: `HỌ VÀ TÊN HỌC VIÊN` — `LUẬN VĂN BÁC SĨ NỘI TRÚ -` — `HÀ NỘI 20...` (xoay dọc 90° từ trên xuống).
2. **Mẫu 2 Lời cam đoan (trang 14):** bản gốc in nhầm cụm `"bảo vệ lấy bằng thạc sĩ"`; cần nhắc người dùng chỉnh thành `"bảo vệ lấy bằng bác sĩ nội trú"` khi dùng cho luận văn BSNT.
3. **Đánh trùng số mục `4.3.`:** bản gốc dùng `4.3.` cho cả *Bảng biểu, hình vẽ, phương trình* (trang 3) và *Viết tắt* (trang 5).
4. **Tổng số trang các chương vs Mục 1:** tổng dải khuyến nghị từng chương (PA1: 63–86 trang; PA2: 58–81 trang) rộng hơn mốc 50–70 trang ở Mục 1; luôn ưu tiên kiểm soát tổng phần nội dung chính gọn trong **50–70 trang A4**.
