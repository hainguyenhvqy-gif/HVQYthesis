# Rà soát văn phong AI trong bài báo y học

Dùng 72 quy tắc để bỏ lời dẫn thừa, sửa câu rập khuôn và nhận ra những kết luận vượt quá dữ liệu. Khi hai cách viết đều chính xác, ưu tiên cách diễn đạt quen thuộc của tác giả và quy định của tạp chí.

**Giới hạn.** Tần suất từ và dấu câu trong một tập hợp bài báo không đủ để kết luận một bản thảo cụ thể có dùng AI. [3, 6] Bộ quy tắc này không cho điểm xác suất sử dụng AI.

## Chọn cách xử lý cho từng chỗ cần rà

| Quyết định | Khi nào áp dụng | Cách làm |
| --- | --- | --- |
| Lược | Bỏ cụm này mà ý khoa học và mạch lập luận vẫn nguyên vẹn. | Bỏ lời dẫn hoặc câu lặp, sau đó đọc lại cả đoạn. |
| Sửa | Ý đã rõ nhưng câu dài, tối nghĩa, dịch sát chữ hoặc cường điệu. | Viết lại bằng chủ thể, hành động và kết quả đã có trong bài. |
| Giữ | Đây là thuật ngữ, điều kiện, mức độ bất định hoặc thông tin bắt buộc. | Giữ nguyên phần mang nghĩa. Chỉ sửa câu chữ xung quanh. |
| Xác minh | Bản sửa sẽ thay đổi dữ kiện, phạm vi, nguồn hoặc mức độ khẳng định. | Đối chiếu bản gốc. Nếu thiếu căn cứ, giữ câu gốc có nhận xét và hỏi tác giả. |


## Ví dụ đọc nhanh

**EN** It is worth noting that no falls were recorded during the 30-day follow-up. → No falls were recorded during the 30-day follow-up.

**VI** Điều đáng lưu ý là không ghi nhận trường hợp té ngã nào trong 30 ngày theo dõi. → Không ghi nhận trường hợp té ngã nào trong 30 ngày theo dõi.

**Lý do.** Lược lời dẫn theo A01. Giữ “ghi nhận” và “trong 30 ngày theo dõi” theo H06 để thể hiện đúng phạm vi quan sát.

## Cách tra cứu

Nhóm A–F rà văn phong và định dạng, G–H rà từng ngôn ngữ, I–L rà số liệu, suy luận, xét nghiệm, mô hình dự báo và bản dịch. Tiếp theo là bảng đối chiếu, ba bảng tra, mục “Rà theo từng phần của bài báo”, ba tình huống, phiếu kiểm và mẫu lệnh. Khi sử dụng tệp này làm hướng dẫn cho công cụ AI, chọn mục “Mẫu lệnh rà soát có thể dùng lại”.

**Tra theo chủ đề.** Có thể bắt đầu từ ví dụ về tiêm chủng (A03), kháng sinh (B02), phục hồi chức năng (D01), ngoại khoa (G02), nội tiết (H02), nhi khoa, tim mạch và sức khỏe thai kỳ (tình huống 1–3).

**Quy ước.** Sau mũi tên, chữ trong ngoặc vuông là chỉ dẫn riêng cho người biên tập. Không chép vào bài. Với “Xác minh”, chỉ dùng câu gợi ý sau khi hồ sơ xác nhận đủ dữ kiện. Mọi số liệu minh họa đều giả định. Các số như [9] dẫn đến nguồn ở cuối tài liệu.

## Quy trình rà soát một bản thảo

Làm trên một bản sao có theo dõi thay đổi. Chuẩn bị bản thảo, bảng số liệu đã duyệt, đề cương, tài liệu trích dẫn và hướng dẫn của tạp chí. Nếu chỉ có đoạn văn, giới hạn phần nhận xét ở những gì có thể kiểm tra từ đoạn đó.

### Bốn lượt đọc

| Lượt | Việc cần làm | Kết quả cần có |
| --- | --- | --- |
| 1. Ghi lại dữ kiện | Đánh dấu thiết kế, nhóm so sánh, mẫu số, thời điểm, tiêu chí đánh giá và mức độ chắc chắn. | Danh sách những nội dung phải giữ. Ghi cả bảng, hình hoặc nguồn đối chiếu. |
| 2. Đọc câu | Tìm cụm từ trong bảng tra. Đọc cả câu trước và sau. Chỉ sửa khi xác định được lỗi cụ thể. | Một quyết định cho mỗi vị trí. Ưu tiên xác minh khi một chỗ đồng thời có lỗi diễn đạt và lỗi nội dung. |
| 3. Đọc đoạn | Đối chiếu câu chủ đề với bằng chứng, chuyển ý, trích dẫn và giới hạn. Đọc riêng phần kết luận. | Đoạn có một ý chính rõ. Không lặp toàn bộ bảng hay tự suy ra cơ chế. |
| 4. So hai bản | Ghép từng mệnh đề EN và VI, rồi so tiêu đề, tóm tắt, thân bài, bảng và chú thích. | Bản có nhận xét, bản chỉnh sửa và danh sách câu hỏi còn chờ tác giả. |


### Cách hiểu bằng chứng

**Từ vựng.** Matsui tổng hợp 135 từ và cụm từ trong 15 nghiên cứu. Năm 2024, tần suất của 103 mục tăng vượt ngưỡng do tác giả đặt ra. Một số xu hướng đã xuất hiện trước ChatGPT. Kobak và cộng sự phân tích hơn 15 triệu tóm tắt tiếng Anh và nêu rõ giới hạn khi xét từng bài. [2, 3]

**Câu và đoạn.** Trong thử nghiệm của Geng và Trotta, khi được yêu cầu tránh một số từ, mô hình dùng các từ đó ít hơn nhưng không bỏ hẳn. [4] Kết quả này chưa cho biết chất lượng biên tập. Cần kiểm tra cấu trúc câu và những điều kiện có thể bị lược mất khi viết lại kết luận. [7, 8]

**Tiếng Việt.** Quy tắc tiếng Việt và ví dụ đối chiếu là đề xuất thực hành, chưa được thẩm định trên kho bài báo y khoa tiếng Việt. Nghiên cứu [18] phân tích đồ án và khóa luận.

**Cách phát hiện câu lặp.** Khi rà đoạn dài, gạch chân hai từ đầu mỗi câu. Nếu nhiều câu cùng mở bằng “Furthermore” hoặc “Ngoài ra”, thử bỏ từ nối rồi đọc lại. Giữ từ nối nào cần để hiểu đúng trình tự, đối lập hoặc ngoại lệ.

Các nguồn nêu cơ sở của nhận định tương ứng. Mã, bốn quyết định, bảng tra và cách viết lại là đề xuất của người biên soạn. Không dùng câu mẫu thay cho hồ sơ nghiên cứu.

## A. Lược những cụm từ không thêm thông tin

Thử bỏ phần mở đầu rồi đọc lại. Chỉ lược khi sự kiện, đối tượng, thời điểm, quan hệ logic và mức độ chắc chắn đều giữ nguyên. [1, 2, 5]

### A01  Lời dẫn (Lược)

- **EN**  It is worth noting that 8 blood samples were excluded. → Eight blood samples were excluded.
- **VI**  Điều đáng lưu ý là 8 mẫu máu đã bị loại. → Tám mẫu máu bị loại.
- **Cách quyết định**  Giữ số mẫu và lý do loại nếu đã nêu. Một người có thể cung cấp nhiều mẫu.

### A02  Tự bình luận (Lược)

- **EN**  Interestingly, resistance rates varied across hospitals. → Resistance rates varied across hospitals.
- **VI**  Một điều thú vị là tỷ lệ kháng thuốc khác nhau giữa các bệnh viện. → Tỷ lệ kháng thuốc khác nhau giữa các bệnh viện.
- **Cách quyết định**  Bỏ lời bình. Giữ tên vi khuẩn, kháng sinh và khoảng thời gian nếu có. Nêu kết quả trái dự kiến trong Bàn luận khi phù hợp.

### A03  Mục đích (Lược)

- **EN**  In order to estimate vaccination coverage, we… → To estimate vaccination coverage, we…
- **VI**  Nhằm mục đích ước tính tỷ lệ bao phủ tiêm chủng, chúng tôi… → Để ước tính tỷ lệ bao phủ tiêm chủng, chúng tôi…
- **Cách quyết định**  Giữ loại vắc xin, số mũi, nhóm tuổi và thời điểm đánh giá nếu đã nêu.

### A04  Lời dẫn bảng (Lược)

- **EN**  It can be seen from Table 2 that 12 infants were born preterm. → Twelve infants were born preterm (Table 2).
- **VI**  Có thể thấy từ Bảng 2 rằng có 12 trẻ sinh non. → Có 12 trẻ sinh non (Bảng 2).
- **Cách quyết định**  Bỏ lời dẫn về việc đọc bảng. Giữ số trẻ, tiêu chí sinh non nếu có và số bảng. Không đổi số trẻ thành số bà mẹ.

### A05  Lặp ý (Lược)

- **EN**  We compared the groups with each other. → We compared the groups.
- **VI**  Chúng tôi tiến hành so sánh các nhóm với nhau. → Chúng tôi so sánh các nhóm.
- **Cách quyết định**  Giữ “pairwise” hoặc “từng cặp” nếu đó là cách so sánh được chỉ định.

### A06  Kết câu rỗng (Lược)

- **EN**  In conclusion, these findings are of great interest. → [Omit this sentence.]
- **VI**  Tóm lại, đây là những kết quả rất đáng quan tâm. → [Bỏ câu này.]
- **Cách quyết định**  Chỉ bỏ khi câu trước đã trả lời mục tiêu. Giữ tiêu đề Conclusions nếu tạp chí yêu cầu.

**Phép thử nhanh.** Bỏ “đáng chú ý” có thể giữ nguyên ý. Bỏ “chưa” trong “chưa ghi nhận tái phát” lại đảo ngược kết quả.

## B. Thay lời khen bằng thông tin có thể kiểm tra

Tìm các từ đánh giá tầm quan trọng, tính mới, quy mô và độ chính xác. Muốn thay bằng thông tin cụ thể, phải có căn cứ trong bản thảo hoặc hồ sơ nghiên cứu. [1, 2, 3, 5, 9]

### B01  Tự nhận mới (Sửa)

- **EN**  Our groundbreaking study assessed home blood pressure monitoring. → We assessed home blood pressure monitoring.
- **VI**  Nghiên cứu đột phá này đánh giá việc theo dõi huyết áp tại nhà. → Chúng tôi đánh giá việc theo dõi huyết áp tại nhà.
- **Cách quyết định**  Nếu có cải tiến, nêu điểm khác với phương pháp đã công bố. Kiểm tra trước khi tự nhận đây là nghiên cứu đầu tiên.

### B02  Tầm quan trọng (Xác minh)

- **EN**  Cultures played a pivotal role. → Antibiotic regimens changed in 6 of 50 patients after culture results became available.
- **VI**  Cấy bệnh phẩm đóng vai trò then chốt. → Phác đồ kháng sinh thay đổi ở 6/50 bệnh nhân sau khi có kết quả cấy.
- **Cách quyết định**  Chỉ dùng khi hồ sơ xác nhận số người và trình tự thời gian. Không quy nguyên nhân thay đổi cho kết quả cấy nếu chưa rõ.

### B03  Phạm vi (Xác minh)

- **EN**  A comprehensive record review → A review of antenatal and delivery records
- **VI**  Rà soát hồ sơ một cách toàn diện → Rà soát hồ sơ khám thai và hồ sơ sinh
- **Cách quyết định**  Xác nhận loại hồ sơ thực sự đã xem. Nếu “comprehensive” nằm trong tên chính thức của công cụ đánh giá, giữ tên đó.

### B04  Mức độ (Xác minh)

- **EN**  A dramatic decrease from 40% to 30% → A decrease of 10 percentage points, from 40% to 30%
- **VI**  Giảm ngoạn mục từ 40% xuống 30% → Giảm 10 điểm phần trăm, từ 40% xuống 30%
- **Cách quyết định**  Chỉ tính lại khi đã xác nhận cùng đại lượng và đúng mốc so sánh. Chênh lệch tuyệt đối là 10 điểm phần trăm, mức giảm tương đối là 25%.

### B05  Ẩn dụ (Sửa)

- **EN**  We explored the complex landscape of barriers to vaccination. → We examined barriers to vaccination.
- **VI**  Chúng tôi tìm hiểu bức tranh phức tạp về các rào cản tiêm chủng. → Chúng tôi khảo sát các rào cản tiêm chủng.
- **Cách quyết định**  Nêu cụ thể rào cản nếu bài đã xác định. Không tự thu hẹp câu hỏi nghiên cứu thành một nguyên nhân duy nhất.

### B06  Hứa hẹn (Xác minh)

- **EN**  A promising marker of kidney injury → A marker associated with acute kidney injury in this cohort
- **VI**  Dấu ấn đầy hứa hẹn của tổn thương thận → Dấu ấn liên quan đến tổn thương thận cấp trong đoàn hệ này
- **Cách quyết định**  Chỉ dùng nếu kết cục là tổn thương thận cấp và có kết quả về mối liên quan. Nếu chưa có, hỏi tác giả.

**Trường hợp cần giữ.** “Major bleeding” có thể là tên một biến cố định nghĩa trước. Không hạ mức độ biến cố chỉ để câu bớt nhấn mạnh.

## C. Chọn động từ đúng với thao tác nghiên cứu

Xác định việc nhóm nghiên cứu đã làm. Chọn động từ gọi đúng thao tác và dùng nhất quán tên biến, kỹ thuật, nhóm so sánh. [1, 2, 3, 5, 9]

### C01  Động từ mơ hồ (Sửa)

- **EN**  We delved into the link between sleep and pain. → We examined the association between sleep and pain.
- **VI**  Chúng tôi đi sâu tìm hiểu mối liên quan giữa giấc ngủ và đau. → Chúng tôi khảo sát mối liên quan giữa giấc ngủ và đau.
- **Cách quyết định**  Giữ cách đo giấc ngủ và đau nếu đã nêu. Không đổi “examined” thành “confirmed”.

### C02  Công cụ (Sửa)

- **EN**  We leveraged spirometry to assess lung function. → We assessed lung function using spirometry.
- **VI**  Chúng tôi tận dụng phép đo hô hấp ký để đánh giá chức năng phổi. → Chúng tôi đánh giá chức năng phổi bằng hô hấp ký.
- **Cách quyết định**  Dùng động từ trực tiếp khi nêu công cụ. Giữ “leverage” nếu đó là thuật ngữ trong chẩn đoán hồi quy.

### C03  Danh từ hóa (Sửa)

- **EN**  We performed an assessment of pain. → We assessed pain.
- **VI**  Chúng tôi tiến hành việc đánh giá đau. → Chúng tôi đánh giá tình trạng đau.
- **Cách quyết định**  Giữ tên thang đo, người chấm và thời điểm. Không rút gọn tên một quy trình chuẩn hóa.

### C04  Nhấn giọng (Sửa)

- **EN**  Figure 2 underscores the decline in pain scores. → Figure 2 shows the decline in pain scores.
- **VI**  Hình 2 nhấn mạnh sự sụt giảm điểm đau. → Hình 2 cho thấy điểm đau giảm.
- **Cách quyết định**  Tách điều số liệu cho thấy khỏi suy luận. Không thay “underscores” bằng “shows” nếu cả nhận định thiếu căn cứ.

### C05  Đổi thuật ngữ (Xác minh)

- **EN**  Patients had positive cultures. These infections… → [Was infection diagnosed?]
- **VI**  Bệnh nhân có kết quả cấy dương tính. Các ca nhiễm khuẩn này… → [Đã chẩn đoán nhiễm khuẩn chưa?]
- **Cách quyết định**  Nếu chỉ có kết quả cấy, gọi đúng là “positive cultures” hay “kết quả cấy dương tính”. Không tự nâng kết quả xét nghiệm thành chẩn đoán.

### C06  Nghĩa chuyên môn (Giữ)

- **EN**  We used robust standard errors. → [Keep “robust standard errors”.]
- **VI**  Chúng tôi sử dụng sai số chuẩn vững. → [Giữ “sai số chuẩn vững”.]
- **Cách quyết định**  “Robust” xác định loại sai số chuẩn. Với “robust findings”, hỏi kết quả có ổn định qua những phân tích nào.

**Kiểm tra thuật ngữ.** Tạo một bảng thuật ngữ riêng cho từng bài. Ghi tên đầy đủ, viết tắt, bản dịch đã chọn, đơn vị đo và các từ dễ bị dùng lẫn.

## D. Sửa cấu trúc câu rập khuôn

Đọc theo từng mệnh đề. Tách câu khi một câu trộn lẫn phương pháp, kết quả và suy đoán. Giữ các quan hệ so sánh, điều kiện và ngoại lệ. [5, 7, 9, 16]

### D01  Đối xứng gượng (Sửa)

- **EN**  We assessed not only balance but also gait. → We assessed balance and gait.
- **VI**  Chúng tôi không chỉ đánh giá thăng bằng mà còn đánh giá dáng đi. → Chúng tôi đánh giá thăng bằng và dáng đi.
- **Cách quyết định**  Giữ cả hai phép đánh giá. Nếu nhấn mạnh phần bổ sung so với nghiên cứu trước, nêu rõ nghiên cứu đối chiếu.

### D02  Bộ ba từ khen (Sửa)

- **EN**  A novel, robust, and powerful rehabilitation program → A rehabilitation program
- **VI**  Chương trình phục hồi chức năng mới, mạnh mẽ và ưu việt → Chương trình phục hồi chức năng
- **Cách quyết định**  Bỏ tính từ tự khen thiếu căn cứ. Giữ đủ các thành phần can thiệp có thật dù có ba mục song song.

### D03  Rào đón lặp (Sửa)

- **EN**  This may potentially suggest residual disease. → This may suggest residual disease.
- **VI**  Dấu hiệu này có thể có khả năng gợi ý còn bệnh. → Dấu hiệu này có thể gợi ý còn bệnh.
- **Cách quyết định**  Giữ “may” và “suggest” cùng hai sắc thái tương ứng “có thể” và “gợi ý”. Chỉ bỏ phần rào đón trùng nghĩa. Nếu từ ngữ chỉ mức độ riêng, hỏi tác giả trước khi lược.

### D04  Mệnh đề treo (Xác minh)

- **EN**  After reviewing the scans, two lesions were found. → [Who reviewed the scans?]
- **VI**  Sau khi đọc phim, hai tổn thương được phát hiện. → [Ai đọc phim và phát hiện tổn thương?]
- **Cách quyết định**  Nếu hồ sơ xác nhận chính bác sĩ chẩn đoán hình ảnh phát hiện cả hai tổn thương, viết “The radiologist identified two lesions on the scans” và “Bác sĩ chẩn đoán hình ảnh phát hiện hai tổn thương trên phim”. Không tự thêm “we”.

### D05  Câu nhiều tầng (Sửa)

- **EN**  We used a test, which was given at baseline, to assess memory. → We assessed memory using a baseline test.
- **VI**  Chúng tôi dùng một bài kiểm tra, vốn được thực hiện lúc ban đầu, để đánh giá trí nhớ. → Chúng tôi đánh giá trí nhớ bằng bài kiểm tra ban đầu.
- **Cách quyết định**  Đặt mốc thời gian gần thao tác. Giữ tên bài kiểm tra. Không tự đồng nhất lần đo ban đầu với lần đo trước can thiệp.

### D06  Bị động có ích (Giữ)

- **EN**  Samples were stored at −80 °C. → [Keep the passive voice.]
- **VI**  Mẫu được bảo quản ở −80 °C. → [Giữ cấu trúc bị động.]
- **Cách quyết định**  Đối tượng chính là mẫu. Nếu người thực hiện ảnh hưởng đến làm mù, chọn mẫu hay đọc phim, cần nêu rõ vai trò.

**Đọc lại sau khi tách.** Xác định rõ từ phủ định chi phối mệnh đề nào. Khi tách hai phát hiện, kiểm tra lại phạm vi của trích dẫn và các từ chỉ thời gian.

## E. Rà mạch lập luận trong đoạn văn

Xác định ý chính của đoạn. Giữ dữ kiện, đối chiếu, giải thích và các giới hạn liên quan. Không ép mọi đoạn vào cùng một khuôn. [1, 5, 7, 8, 9]

### E01  Mở bài chung (Lược)

- **EN**  In today’s rapidly evolving world of medicine, falls remain a concern in older adults. → Falls remain a concern in older adults.
- **VI**  Trong bối cảnh y học phát triển nhanh, té ngã vẫn đáng lo ở người cao tuổi. → Té ngã vẫn đáng lo ở người cao tuổi.
- **Cách quyết định**  Nếu câu vẫn chung, nêu vấn đề cụ thể có nguồn. Có thể bỏ cả câu khi câu sau đã nêu đủ vấn đề và quần thể.

### E02  Từ nối dồn dập (Sửa)

- **EN**  Moreover, we measured height. Furthermore, we measured weight. → We measured height and weight.
- **VI**  Hơn nữa, chúng tôi đo chiều cao. Bên cạnh đó, chúng tôi đo cân nặng. → Chúng tôi đo chiều cao và cân nặng.
- **Cách quyết định**  Gộp nếu cùng đối tượng và thời điểm. Giữ từ nối nếu hai mệnh đề thực sự đối lập hay có điều kiện khác nhau.

### E03  Từ quy chiếu (Xác minh)

- **EN**  Follow-up was short. Events were rare. This limited precision. → [Which factor limited precision, or did both?]
- **VI**  Thời gian theo dõi ngắn. Có ít biến cố. Điều này làm giảm độ chính xác. → [Tác giả muốn nói đến yếu tố nào hay cả hai?]
- **Cách quyết định**  Sau khi xác nhận, thay “this” bằng đối tượng cụ thể. Giữ đủ hai dữ kiện ban đầu, kể cả khi chỉ một yếu tố giải thích nhận định cuối.

### E04  So sánh chung chung (Xác minh)

- **EN**  Our results align with prior work. → Both studies found fewer falls in the exercise group.
- **VI**  Kết quả phù hợp với y văn. → Cả hai nghiên cứu đều ghi nhận ít lần té ngã hơn ở nhóm tập luyện.
- **Cách quyết định**  Xác minh nhóm so sánh, chiều khác biệt, thời gian và nguồn. Phân biệt số lần ngã với số người bị ngã.

### E05  Lặp kết quả (Lược)

- **EN**  The median was 6 months. Overall, this indicates a median of 6 months. → The median was 6 months.
- **VI**  Trung vị là 6 tháng. Nhìn chung, kết quả cho thấy trung vị là 6 tháng. → Trung vị là 6 tháng.
- **Cách quyết định**  Bỏ câu nhắc lại trong cùng đoạn. Giữ thông tin định danh biến, khoảng tứ phân vị và những chỗ tóm tắt cần thiết.

### E06  Kết đoạn theo mẫu (Xác minh)

- **EN**  More research is needed. → External validation in a separate cohort is needed.
- **VI**  Cần có thêm nhiều nghiên cứu trong tương lai. → Cần kiểm định mô hình trên một đoàn hệ độc lập.
- **Cách quyết định**  Chỉ nêu bước này nếu chưa có kiểm định ngoài và đây là hạn chế phù hợp. Không tự thêm đề xuất ngoài mục tiêu.

**Độ dài đoạn.** Ba đoạn dài bằng nhau chưa đủ lý do để sửa. Chỉ chia hoặc gộp khi chủ đề đổi, ý bị lặp hoặc quan hệ giữa các câu không rõ.

## F. Dấu câu, định dạng và dấu vết hội thoại

Rà cả bảng, chú thích và phụ lục. Câu thoại hay lời nhắc có thể là dữ liệu nghiên cứu. Phân biệt chúng với lời trao đổi vô tình lọt vào bản thảo. [1, 5, 6, 9, 10, 25]

### F01  Gạch ngang dài (Sửa)

- **EN**  Pain was reassessed — as planned — at week 6. → Pain was reassessed as planned at week 6.
- **VI**  Mức độ đau được đánh giá lại — theo kế hoạch — ở tuần 6. → Mức độ đau được đánh giá lại theo kế hoạch vào tuần 6.
- **Cách quyết định**  Giữ dấu khi cần để đọc rõ. Phân biệt dấu chen ý với dấu nối, khoảng số 5–10 và dấu âm −2,4.

### F02  Định dạng thừa (Sửa)

- **EN**  `**Key result**` The AUC was 0.81. → The AUC was 0.81.
- **VI**  `**Kết quả chính**` AUC đạt 0,81. → AUC là 0,81.
- **Cách quyết định**  Gỡ dấu Markdown nếu đó là ký tự thừa. Giữ nhãn bắt buộc, số mũ, chỉ số dưới, chữ nghiêng và ký hiệu gen.

### F03  Lời thoại (Lược)

- **EN**  Certainly! Here is the revised paragraph. → [Delete the preface.]
- **VI**  Chắc chắn rồi! Dưới đây là đoạn đã chỉnh sửa. → [Bỏ lời dẫn.]
- **Cách quyết định**  Chỉ lược phần giao tiếp lọt vào bản thảo. Giữ trích đoạn hội thoại có chủ đích trong nghiên cứu định tính hoặc đánh giá AI.

### F04  Chỗ trống (Xác minh)

- **EN**  The cohort included [insert n] patients. → [Check the participant flow diagram.]
- **VI**  Nghiên cứu gồm [điền n] bệnh nhân. → [Kiểm tra sơ đồ tuyển chọn.]
- **Cách quyết định**  Rà cả “XX”, “TBD”, ngoặc rỗng và mã trích dẫn lỗi. Không tự điền, xóa để che thiếu sót hay đoán từ tổng khác.

### F05  Thiếu nguồn (Xác minh)

- **EN**  Prior work supports this claim [REF]. → [Identify and read the source.]
- **VI**  Nghiên cứu trước đây ủng hộ nhận định này [nguồn]. → [Tìm và đọc bài gốc.]
- **Cách quyết định**  Kiểm tra tác giả, DOI, loại nghiên cứu và chính nhận định. Nếu thiếu nguồn, ghi câu hỏi cho tác giả ngoài văn bản sạch.

### F06  Khai báo AI (Giữ)

- **EN**  We used [tool] for language editing. → [Retain the verified disclosure.]
- **VI**  Nhóm tác giả dùng [công cụ] để hiệu đính ngôn ngữ. → [Giữ khai báo đã xác minh.]
- **Cách quyết định**  Theo ICMJE, nêu hỗ trợ viết ở Lời cảm ơn. Nêu việc dùng AI thu thập, phân tích dữ liệu hoặc tạo hình ở Phương pháp. Mô tả trong thư gửi tòa soạn. [25]

**Dấu câu.** Czuma chỉ đánh giá tần suất dấu gạch ngang dài trên tập văn bản. Một dấu câu riêng lẻ không xác định được tác giả đã dùng AI. [6]

## G. Làm câu tiếng Anh chính xác và tự nhiên

Đọc từng ngôn ngữ độc lập. Chỉ sửa khi cách diễn đạt trong chính ngôn ngữ ấy gây hiểu nhầm hoặc làm câu kém rõ. G03 có hai quyết định khác nhau. [5, 9, 16]

### G01  Chủ ngữ giả (Sửa)

- **EN**  There were 15 patients who had fever. → Fifteen patients had fever.
- **VI**  Có 15 bệnh nhân là những người bị sốt. → Có 15 bệnh nhân sốt.
- **Cách quyết định**  Giữ “there was” nếu cần diễn đạt sự hiện diện hay vắng mặt và cách đó dễ đọc hơn.

### G02  Chuỗi danh từ (Xác minh)

- **EN**  Preoperative wound size assessment → [Was wound size measured or assessed qualitatively?]
- **VI**  Đánh giá kích thước vết thương trước mổ → [Có đo kích thước hay chỉ mô tả vết thương?]
- **Cách quyết định**  Chỉ dùng “Measurement of wound size before surgery” và “Đo kích thước vết thương trước phẫu thuật” khi hồ sơ xác nhận việc đo.

### G03  Vế so sánh (EN Sửa, VI Giữ)

- **EN**  Survival in group A was longer than group B. → Survival was longer in group A than in group B.
- **VI**  Thời gian sống thêm của nhóm A dài hơn nhóm B. → [Giữ nguyên câu tiếng Việt.]
- **Cách quyết định**  Bản Anh so thời gian với nhóm người. Trong bản Việt, lược phần lặp ở vế sau vẫn rõ nghĩa. Quyết định riêng theo ngôn ngữ.

### G04  Phạm vi “only” (Xác minh)

- **EN**  We only measured glucose at baseline. → [Does “only” limit the test or the time?]
- **VI**  Chúng tôi chỉ đo đường huyết lúc ban đầu. → [Giới hạn chỉ số hay thời điểm?]
- **Cách quyết định**  Nếu giới hạn thời điểm, dùng “We measured glucose only at baseline” và “Đường huyết chỉ được đo ở thời điểm ban đầu”.

### G05  Ghép số (Sửa)

- **EN**  Fever and cough affected 8 and 6 children, respectively. → Eight children had fever and six had cough.
- **VI**  Có lần lượt 8 và 6 trẻ bị sốt và ho. → Có 8 trẻ bị sốt và 6 trẻ bị ho.
- **Cách quyết định**  Không cộng thành 14 trẻ nếu một trẻ có thể có cả hai triệu chứng. Giữ “respectively” khi danh sách đã rõ.

### G06  Thì và thời điểm (Giữ)

- **EN**  We measured grip strength. Figure 1 shows the results. → [Keep both tenses.]
- **VI**  Chúng tôi đo lực bóp tay. Hình 1 trình bày kết quả. → [Giữ cách diễn đạt.]
- **Cách quyết định**  Trong tiếng Anh, thao tác đã thực hiện và thông tin trên hình có thể dùng hai thì khác nhau. Không buộc đồng nhất.

**Vị trí từ hạn định.** “Only 15 patients received insulin” giới hạn số người. “Fifteen patients received insulin only” có thể giới hạn loại điều trị. Nếu chưa rõ, hỏi tác giả.

## H. Gỡ lối dịch sát chữ trong tiếng Việt

Đây là các đề xuất thực hành của người biên soạn, chưa được thẩm định trên kho bài báo y khoa tiếng Việt. Đọc câu tiếng Việt độc lập, sau đó đối chiếu với ý gốc.

### H01  Người chấm (Xác minh)

- **EN**  An assessment of pain intensity was performed. → [Who rated the pain?]
- **VI**  Việc đánh giá mức độ đau đã được thực hiện. → [Ai đánh giá và dùng thang nào?]
- **Cách quyết định**  Khi phiếu xác nhận người bệnh tự chấm, có thể viết “Patients rated their pain” và “Người bệnh tự chấm mức độ đau”. Nếu chưa rõ, hỏi tác giả.

### H02  Lạm dụng “ghi nhận” (Sửa)

- **EN**  A drop in fasting glucose was observed. → Fasting glucose decreased.
- **VI**  Nghiên cứu ghi nhận có sự giảm về nồng độ glucose máu lúc đói. → Nồng độ glucose máu lúc đói giảm.
- **Cách quyết định**  Giữ “ghi nhận” trong “không ghi nhận biến cố” để tránh khẳng định biến cố chắc chắn không xảy ra.

### H03  Quan hệ từ thừa (Sửa)

- **EN**  With regard to length of stay, the median was 5 days. → Median length of stay was 5 days.
- **VI**  Xét về mặt thời gian nằm viện, trung vị là 5 ngày. → Thời gian nằm viện trung vị là 5 ngày.
- **Cách quyết định**  Bỏ phần dẫn khi chủ đề đã rõ. Nếu so sánh giữa các khoa, giữ tên khoa và mốc bắt đầu tính thời gian.

### H04  Lặp lượng từ (Sửa)

- **EN**  A total of 32 infants were enrolled. → Thirty-two infants were enrolled.
- **VI**  Có tổng cộng tất cả 32 trẻ sơ sinh được thu nhận. → Có 32 trẻ sơ sinh được thu nhận.
- **Cách quyết định**  Không lẫn số được sàng lọc, đủ tiêu chuẩn, thu nhận và đưa vào phân tích. Giữ từ “tổng” khi cần phân biệt với nhóm con.

### H05  Thiếu chủ ngữ (Sửa)

- **EN**  It was shown by the audit that 3 charts were incomplete. → The audit identified 3 incomplete charts.
- **VI**  Qua kiểm tra cho thấy có 3 bệnh án chưa đầy đủ. → Kết quả kiểm tra cho thấy 3 bệnh án chưa đầy đủ.
- **Cách quyết định**  Tránh tự gán việc kiểm tra cho nhóm nghiên cứu nếu chưa biết người thực hiện. Giữ số bệnh án, không đổi thành số người bệnh.

### H06  Phủ định có giới hạn (Giữ)

- **EN**  No falls were recorded during the 30-day follow-up. → [Keep “recorded” and the time frame.]
- **VI**  Không ghi nhận trường hợp té ngã nào trong 30 ngày theo dõi. → [Giữ “ghi nhận” và “trong 30 ngày theo dõi”.]
- **Cách quyết định**  Không rút thành “không ai bị ngã”. Phạm vi theo dõi và khả năng ghi nhận là một phần của kết quả.

**Chuẩn hóa trong từng bài.** Chọn “người bệnh” hoặc “bệnh nhân” theo văn cảnh và quy định của tạp chí. “Người tham gia” có thể bao gồm cả người khỏe mạnh.

## I. Số liệu và cách diễn đạt kết quả thống kê

Đối chiếu với bảng đã duyệt trước khi thay tính từ bằng số. CI là khoảng tin cậy (KTC). Các số dưới đây chỉ minh họa cách viết. [9, 12, 13, 22, 23]

### I01  Mẫu số (Xác minh)

- **EN**  Many children were readmitted. → Twelve of 60 children (20%) were readmitted.
- **VI**  Nhiều trẻ phải tái nhập viện. → Có 12/60 trẻ (20%) tái nhập viện.
- **Cách quyết định**  Chỉ dùng khi bảng gốc ghi 12 trong 60 trẻ cùng thời gian theo dõi. Giữ riêng số lượt nhập viện.

### I02  Ý nghĩa thống kê (Xác minh)

- **EN**  A significant clinical benefit (p = 0.02) → The mean difference was 1.2 points (95% CI 0.2 to 2.2, p = 0.02).
- **VI**  Lợi ích lâm sàng đáng kể (p = 0,02) → Chênh lệch trung bình là 1,2 điểm (KTC 95% từ 0,2 đến 2,2, p = 0,02).
- **Cách quyết định**  Chỉ dùng khi bảng có đủ số liệu. Giữ kết luận về lợi ích nếu có căn cứ. Xem chiều thang đo và ngưỡng lợi ích lâm sàng. Giá trị p không cho biết độ lớn lợi ích. [12]

### I03  Kết quả bất định (Xác minh)

- **EN**  The treatments were equivalent (p = 0.31). → We found no statistically significant difference (p = 0.31).
- **VI**  Hai phương pháp điều trị tương đương (p = 0,31). → Chưa ghi nhận khác biệt có ý nghĩa thống kê (p = 0,31).
- **Cách quyết định**  Ví dụ kiểm định ưu thế với ngưỡng 0,05. Báo ước lượng và KTC nếu có. Chỉ kết luận tương đương khi thiết kế và biên cho phép. [13]

### I04  Đại lượng (Giữ)

- **EN**  The adjusted odds ratio was 1.60. → [Keep “adjusted odds ratio”.]
- **VI**  Tỷ số chênh đã hiệu chỉnh là 1,60. → [Giữ nguyên tên đại lượng.]
- **Cách quyết định**  Phân biệt tỷ số chênh (OR), nguy cơ tương đối (RR) và tỷ số nguy hại (HR). Giữ nhóm tham chiếu, mức tăng của biến và tình trạng hiệu chỉnh.

### I05  Độ phân tán (Giữ)

- **EN**  Median 8 days (IQR 5–12) → [Keep the median and IQR.]
- **VI**  Trung vị 8 ngày (khoảng tứ phân vị 5–12) → [Giữ trung vị và khoảng tứ phân vị.]
- **Cách quyết định**  Giữ loại thống kê gốc. Không đổi khoảng tứ phân vị thành khoảng tin cậy, khoảng biến thiên hoặc độ lệch chuẩn.

### I06  Đơn vị phân tích (Xác minh)

- **EN**  40 patients tested positive. → Forty lesions tested positive in 23 patients.
- **VI**  Có 40 bệnh nhân dương tính. → Có 40 tổn thương dương tính ở 23 bệnh nhân.
- **Cách quyết định**  Chỉ sửa nếu bảng gốc xác nhận cả hai số và tiêu chí dương tính ở cấp tổn thương. Không đổi “dương tính” thành “tăng hấp thu”.

**Khi có mâu thuẫn.** Nếu bảng ghi 12/60 và bản tóm tắt ghi 12/65, ghi rõ hai vị trí rồi hỏi tác giả. Không tự chọn con số xuất hiện nhiều hơn.

## J. Giới hạn suy luận trong bài y học

Đối chiếu động từ với thiết kế và kết quả. Chỉ viết lại khi có đủ dữ liệu. [8, 9, 19, 21, 26]

### J01  Nhân quả (Xác minh)

- **EN**  Short sleep caused hypertension. → Short sleep was associated with hypertension.
- **VI**  Ngủ ít gây tăng huyết áp. → Ngủ ít có liên quan đến tăng huyết áp.
- **Cách quyết định**  Nếu bài chỉ xét liên quan, tránh động từ nhân quả. Với nghiên cứu ước lượng tác động nhân quả, xem thiết kế và giả định trước khi sửa. [19]

### J02  Dự báo (Xác minh)

- **EN**  X independently predicted death. → X was associated with mortality after adjustment for age.
- **VI**  X dự báo độc lập tử vong. → X liên quan đến tử vong sau khi hiệu chỉnh theo tuổi.
- **Cách quyết định**  Ví dụ giả định chỉ hiệu chỉnh theo tuổi. Không thêm biến mới. Phân biệt hệ số liên quan với hiệu năng dự báo của mô hình. [15]

### J03  Cơ chế (Xác minh)

- **EN**  Inflammation explains the difference. → [Was inflammation measured?]
- **VI**  Viêm giải thích sự khác biệt. → [Nghiên cứu có đo tình trạng viêm không?]
- **Cách quyết định**  Chỉ nêu cơ chế giả định có căn cứ trong Bàn luận. Không tự khẳng định đã đo hay chưa đo.

### J04  Phạm vi (Xác minh)

- **EN**  The findings apply to all patients. → We observed this association in adults treated at one center.
- **VI**  Kết quả áp dụng cho mọi bệnh nhân. → Chúng tôi ghi nhận mối liên quan ở người lớn điều trị tại một trung tâm.
- **Cách quyết định**  Chỉ khôi phục các giới hạn đã có trong hồ sơ, như tuổi, nơi tuyển mẫu hoặc giai đoạn bệnh.

### J05  Phân nhóm (Xác minh)

- **EN**  The treatment worked only in women. → At week 12, the mean difference in systolic blood pressure (intervention minus control) was −5.0 mmHg in women (95% CI −8.9 to −1.1) and −2.0 mmHg in men (95% CI −5.9 to 1.9). The difference in treatment effects (women minus men) was −3.0 mmHg (95% CI −8.5 to 2.5, p for interaction = 0.29).
- **VI**  Điều trị chỉ hiệu quả ở nữ. → Ở tuần 12, chênh lệch huyết áp tâm thu trung bình (can thiệp trừ chứng) là −5,0 mmHg ở nữ (KTC 95% từ −8,9 đến −1,1) và −2,0 mmHg ở nam (KTC 95% từ −5,9 đến 1,9). Chênh lệch hiệu quả điều trị giữa hai giới (nữ trừ nam) là −3,0 mmHg (KTC 95% từ −8,5 đến 2,5, p tương tác = 0,29).
- **Cách quyết định**  Số liệu giả định ở tình huống 2. Lấy trung bình nhóm can thiệp trừ trung bình nhóm chứng. Báo cả ước lượng tương tác và KTC nếu có. Thiếu kết quả thì giữ câu gốc và hỏi, không suy từ hai p riêng. [21, 26]

### J06  Thăm dò (Giữ)

- **EN**  In an exploratory analysis, X was associated with Y. → [Keep “exploratory”.]
- **VI**  Trong phân tích thăm dò, X liên quan đến Y. → [Giữ “thăm dò”.]
- **Cách quyết định**  Giữ đúng tính chất phân tích. Không nâng một phát hiện phụ thành kết cục chính.

**Phân nhóm.** Hai giá trị p riêng lẻ không kiểm định sự khác biệt giữa các hiệu quả. Xem tình huống 2.

## K. Xét nghiệm, chẩn đoán và mô hình dự báo

Phân biệt tiêu chí chẩn đoán, hiệu năng dự báo và lợi ích cho người bệnh. Xác nhận cách chọn ngưỡng, tập đánh giá và thời điểm đo. [9, 11, 14, 15, 17, 20]

### K01  Độ chính xác (Xác minh)

- **EN**  The test was highly accurate. → Sensitivity was 90% (45/50) and specificity was 80% (40/50).
- **VI**  Xét nghiệm có độ chính xác rất cao. → Độ nhạy là 90% (45/50) và độ đặc hiệu là 80% (40/50).
- **Cách quyết định**  Chỉ dùng nếu bảng gốc có đủ số ca. Kiểm tra ngưỡng, chuẩn tham chiếu, KTC và kết quả không xác định. [14]

### K02  AUC (Xác minh)

- **EN**  The model is clinically useful. → The model had an AUC of 0.81 in the test set.
- **VI**  Mô hình có giá trị lâm sàng cao. → AUC của mô hình trên tập kiểm tra là 0,81.
- **Cách quyết định**  Chỉ dùng nếu đã kiểm tra tập đánh giá và AUC. AUC của đường cong ROC phản ánh khả năng phân biệt. Đánh giá riêng hiệu chuẩn và lợi ích lâm sàng. [15, 20]

### K03  Kiểm định (Xác minh)

- **EN**  The model was externally validated. → We used fivefold cross-validation within the study cohort.
- **VI**  Mô hình đã được kiểm định ngoài. → Chúng tôi kiểm định chéo 5 phần trong đoàn hệ nghiên cứu.
- **Cách quyết định**  Chỉ sửa khi đúng phương pháp. Chia ngẫu nhiên dữ liệu cùng nguồn hoặc kiểm định chéo trong đoàn hệ là đánh giá nội bộ. [15]

### K04  Thời điểm (Giữ)

- **EN**  Baseline HbA1c was associated with treatment response. → [Keep “baseline” and “HbA1c”.]
- **VI**  HbA1c ban đầu liên quan đến đáp ứng điều trị. → [Giữ “ban đầu” và “HbA1c”.]
- **Cách quyết định**  Không đổi giá trị ban đầu thành mức thay đổi HbA1c. Giữ định nghĩa đáp ứng và thời điểm đánh giá.

### K05  Chọn ngưỡng (Xác minh)

- **EN**  The cutoff was validated. → We selected and assessed the cutoff in the same sample.
- **VI**  Ngưỡng đã được kiểm định. → Chúng tôi chọn và đánh giá ngưỡng trên cùng một mẫu.
- **Cách quyết định**  Nếu chọn ngưỡng để đạt hiệu năng cao nhất rồi báo kết quả ngay trên mẫu đó, ước lượng có thể lạc quan. Áp dụng cho điểm nguy cơ, xét nghiệm hay SUVmax trên PET/CT. [14, 17]

### K06  Mức nghi ngờ (Giữ)

- **EN**  The presentation suggested bacterial meningitis. → [Keep “suggested”.]
- **VI**  Biểu hiện lâm sàng gợi ý viêm màng não do vi khuẩn. → [Giữ “gợi ý”.]
- **Cách quyết định**  Không tự chuyển nghi ngờ thành ca xác định. Kiểm tra định nghĩa ca bệnh và kết quả xác nhận nếu có.

**Kiểm tra ngưỡng.** Đối chiếu xem ngưỡng được định trước hay chọn sau khi xem dữ liệu. Xác định mẫu dùng để chọn ngưỡng và mẫu dùng để đánh giá. [14, 17]

## L. Đối chiếu hai ngôn ngữ và kiểm tra nguồn

Đối chiếu từng mệnh đề. Phát hiện hai bản khác nghĩa thì ghi lại cả hai và kiểm tra hồ sơ trước khi sửa. Xem thêm bảng đối chiếu ngay sau L06. [8, 9, 10, 11]

### L01  Phạm vi phủ định (Giữ)

- **EN**  Not all patients responded. → [Keep “not all”.]
- **VI**  Không phải tất cả bệnh nhân đều đáp ứng. → [Giữ “không phải tất cả”.]
- **Cách quyết định**  Giữ phạm vi của “not all”. “No patients responded” có nghĩa là không một bệnh nhân nào đáp ứng.

### L02  Dữ liệu thiếu (Xác minh)

- **EN**  No adverse events occurred. → [Were events monitored and reported?]
- **VI**  Không có dữ liệu về biến cố bất lợi. → [Có theo dõi biến cố không? Đã có kết quả chưa?]
- **Cách quyết định**  Hai bản gốc khác nghĩa. Phân biệt không xảy ra, không ghi nhận trong theo dõi, không thu thập và không báo cáo. Chưa rõ thì giữ cả hai bản kèm câu hỏi riêng.

### L03  Ranh giới (Giữ)

- **EN**  Age ≥ 18 years and follow-up > 6 months → [Keep both inequalities.]
- **VI**  Tuổi ≥ 18 và theo dõi > 6 tháng → [Giữ đúng cả hai dấu so sánh.]
- **Cách quyết định**  “At least” bao gồm giá trị biên. “More than” loại giá trị biên. Giữ đúng “và” hay “hoặc”, dấu âm và đơn vị.

### L04  Câu ghép dẫn nguồn (Xác minh)

- **EN**  A predicts B and improves survival [X]. → [Keep both clauses. Which source supports improved survival?]
- **VI**  A dự báo B và cải thiện sống còn [X]. → [Giữ cả hai vế. Nguồn nào chứng minh việc cải thiện sống còn?]
- **Cách quyết định**  Nếu nguồn X chỉ hỗ trợ vế đầu, giữ nguyên câu gốc trong bản làm việc và hỏi tác giả về vế sau. Chưa chốt câu để nộp. [X] là ký hiệu minh họa.

### L05  Trích nguyên văn (Giữ)

- **EN**  “I felt exhausted.” → [Retain the verified quotation.]
- **VI**  “Tôi thấy kiệt sức.” → [Giữ lời dịch đã đối chiếu.]
- **Cách quyết định**  Giữ nguyên lời người tham gia, tên thang đo và câu hỏi chuẩn hóa. Phân biệt trích nguyên văn với bản dịch. Nêu cách dịch khi cần.

### L06  Hồ sơ đạo đức (Xác minh)

- **EN**  Ethics approval was obtained. → [Check the approval letter before editing.]
- **VI**  Nghiên cứu được phê duyệt đạo đức. → [Kiểm tra văn bản phê duyệt trước khi sửa.]
- **Cách quyết định**  Không tự thêm mã, ngày, tên hội đồng, đồng thuận hay miễn đồng thuận. Giữ đúng loại văn bản và xác nhận tình trạng thực tế.

**Trước khi nộp.** Chỉ xử lý xong một điểm mâu thuẫn khi cả hai bản đã khớp nguồn được xác nhận. Không xóa câu hỏi nội bộ khi chưa có câu trả lời.

## Những điểm dễ đổi nghĩa khi dịch Anh – Việt

Tách mỗi câu thành các ý có thể kiểm tra. So cùng sự kiện, phủ định, mức độ chắc chắn, mẫu số và thời gian quan sát. Bảng này bổ sung cho L01–L06. Cách dịch là đề xuất biên tập.

| Cần đối chiếu | Bản tiếng Anh | Bản tiếng Việt | Điều cần giữ |
| --- | --- | --- | --- |
| Mức chắc chắn | This may suggest residual disease. | Dấu hiệu này có thể gợi ý còn bệnh. | Giữ cả “có thể” và “gợi ý”. Không tự đổi thành “xác nhận”. Xem D03. |
| Ý nghĩa thống kê | The difference was statistically significant. | Khác biệt có ý nghĩa thống kê. | Không dịch thành “đáng kể về lâm sàng”. Đọc giả thuyết và phân tích. [9, 12] |
| Từ đa nghĩa | A significant reduction in pain | [Hỏi tác giả xem “significant” chỉ mức giảm hay ý nghĩa thống kê.] | “Đáng kể” nói về mức độ nếu có căn cứ. Nếu chỉ rõ tiêu chí thống kê, dùng “có ý nghĩa thống kê”. |
| Hiện mắc | On the survey date, 12 of 100 children (12%) had asthma. | Vào ngày khảo sát, 12/100 trẻ (12%) mắc hen. | Prevalence tính cả ca cũ và mới đang mắc tại mốc khảo sát. [27] |
| Mới mắc tích lũy | Among 100 initially unaffected children, 4 developed asthma within one year. | Trong 100 trẻ ban đầu không mắc hen, 4 trẻ mắc mới trong một năm. | Incidence proportion dùng số người có nguy cơ lúc đầu. Ví dụ giả định theo dõi đủ. [27] |
| Mật độ mới mắc | Incidence rate of 4 cases per 100 person-years | Mật độ mới mắc là 4 ca trên 100 người-năm. | Mẫu số là tổng thời gian theo dõi có nguy cơ. Không đổi thành 4%. [27] |
| Dấu thập phân | Mean change −1.50 kg (95% CI −2.10 to −0.90) | Thay đổi trung bình −1,50 kg (KTC 95% từ −2,10 đến −0,90). | Giữ dấu âm, hai cận và số chữ số thập phân. Theo quy định tạp chí. [28] |
| Ngưỡng | At least 6 weeks of follow-up | Theo dõi ít nhất 6 tuần. | Bao gồm đúng 6 tuần. “More than 6 weeks” loại mốc này. Xem L03. |
| Chênh lệch | A drop of 10 percentage points, from 40% to 30%. | Giảm từ 40% xuống 30%, tức 10 điểm phần trăm. | Giảm tương đối 25% so với 40%. Kiểm tra cùng đại lượng trước khi tính. Xem B04. |


**Khi chuẩn hóa.** Tạp chí có thể dùng cùng một dấu thập phân cho hai bản. Không thay toàn bộ dấu chấm và dấu phẩy vì có thể làm hỏng giá trị số, DOI, số phiên bản và mã định danh.

## Bảng tra lời dẫn và động từ

Dùng chức năng Tìm trong Word. Đọc cả câu trước và câu sau. Hai cột nhóm các cụm cùng chức năng. Không dịch từng từ theo thứ tự liệt kê. Dấu gạch chéo tách các mục. [1, 2, 5]

| Mã | Tìm trong bản Anh | Tìm trong bản Việt | Cách rà |
| --- | --- | --- | --- |
| A01 | it is important to note that / it should be noted that / it is worth mentioning that / notably | cần lưu ý rằng / điều đáng nói là / một điểm đáng chú ý là / đáng lưu ý là | Lược lời dẫn nếu ý chính đứng độc lập. Giữ cảnh báo an toàn cụ thể. |
| A02 | remarkably / surprisingly / intriguingly / interestingly | đáng ngạc nhiên là / thú vị thay / đáng chú ý hơn cả / một cách bất ngờ | Nêu sự khác biệt với giả thuyết, nếu có. Bỏ phản ứng cảm tính. |
| A03 | for the purpose of / in order to / with a view to / so as to | nhằm mục đích / với mục đích là / để có thể / với mong muốn | Dùng “to” hoặc “để” khi diễn đạt mục tiêu. Giữ từ chỉ khả năng nếu cần. |
| A04 | as can be seen / as shown above / it is apparent that / it is clear that | như có thể thấy / như đã nêu trên / rõ ràng là / có thể nhận thấy rằng | Đưa kết quả lên trước, kèm đúng số bảng hoặc hình. |
| E01 | in recent years / in the modern era / in the realm of / in the context of | trong những năm gần đây / trong thời đại ngày nay / trong lĩnh vực / trong bối cảnh | Nêu giai đoạn, bệnh hoặc quần thể cụ thể. Giữ bối cảnh xác định phạm vi. |
| C01 | delve into / dive deep into / shed light on / gain insights into | đi sâu vào / đào sâu nghiên cứu / làm sáng tỏ / mang lại hiểu biết sâu sắc về | Chọn “assess”, “compare”, “estimate” theo thao tác thật. |
| C02 | leverage / utilize / harness / capitalize on | tận dụng / khai thác tối đa / ứng dụng một cách hiệu quả / phát huy sức mạnh của | Dùng “use” hoặc “dùng” nếu chỉ nói về công cụ. Giữ nghĩa chuyên môn. |
| C03 | conduct an evaluation of / perform an analysis of / carry out a comparison of / make a determination of | tiến hành đánh giá / thực hiện phân tích / tiến hành việc so sánh / thực hiện việc xác định | Dùng động từ trực tiếp. Giữ tên kỹ thuật và thể thức phân tích. |
| C04 | highlight / underscore / showcase / serve as a testament to | nhấn mạnh / làm nổi bật / minh chứng rõ nét / là minh chứng cho | Dùng “show” hoặc “cho thấy” nếu hình mô tả. Tách quan sát khỏi suy luận. |
| H03 | with regard to / as far as … is concerned / in terms of / in relation to | xét về mặt / liên quan đến vấn đề / trên phương diện / đối với vấn đề | Đưa tên biến lên đầu câu. Giữ quan hệ nếu đó là chính mối liên quan cần đo. |


Ba bảng tra gồm tổng cộng 120 gợi ý cho mỗi ngôn ngữ, mỗi bảng có 40. Người biên soạn chọn và mở rộng theo chức năng. Xem danh sách 135 mục của Matsui trong tài liệu [2].

## Bảng tra từ nối và lời đánh giá

Đánh dấu nơi nhiều tính từ hoặc từ nối cùng thực hiện một chức năng. Đọc lại đoạn văn sau khi rút gọn để chắc rằng quan hệ lập luận vẫn rõ. [1–5, 7]

| Mã | Tìm trong bản Anh | Tìm trong bản Việt | Cách rà |
| --- | --- | --- | --- |
| E02 | furthermore / moreover / additionally / in addition | hơn nữa / thêm vào đó / bên cạnh đó / ngoài ra | Giữ khi cần đánh dấu ý bổ sung. Tránh nối máy móc từng câu. |
| E05 | taken together / overall / to sum up / in conclusion | tựu trung lại / nhìn chung / tóm lại / có thể kết luận rằng | Giữ một câu tổng hợp có nội dung mới hoặc tiêu đề bắt buộc. |
| B01 | groundbreaking / game-changing / unprecedented / state-of-the-art | mang tính đột phá / mang tính cách mạng / chưa từng có / tiên tiến nhất | Nêu cải tiến cụ thể và đối chứng. Kiểm tra nguồn trước khi so sánh. |
| B02 | pivotal / paramount / crucial / instrumental | then chốt / tối quan trọng / đóng vai trò thiết yếu / có ý nghĩa hết sức to lớn | Nêu chức năng, dữ kiện hoặc quyết định thay đổi. Giữ “pivotal trial” nếu đúng nghĩa. |
| B03 | comprehensive / holistic / multifaceted / nuanced | toàn diện / tổng thể / đa chiều / đa khía cạnh | Nêu từng thành phần thực sự được đánh giá. Không sửa tên công cụ chuẩn. |
| B04 | dramatically / substantially / markedly / considerably | ngoạn mục / đáng kể / rõ rệt / một cách đáng kể | Báo độ lớn và đơn vị. Giữ phân độ chính thức, chẳng hạn mức độ đau. |
| B05 | intricate interplay / rich tapestry / evolving landscape / complex web | sự tương tác phức tạp / bức tranh đa sắc / bối cảnh không ngừng thay đổi / mạng lưới phức tạp | Nêu biến và mối quan hệ. Giữ “network” khi nghiên cứu thật sự xây mạng. |
| B06 | holds promise / paves the way / opens new avenues / unlocks potential | đầy hứa hẹn / mở đường / mở ra hướng đi mới / khai mở tiềm năng | Nêu bước cần kiểm chứng và lý do. Không tự thêm khuyến cáo. |
| C06 | robust / reliable / reproducible / consistent | vững chắc / đáng tin cậy / có thể tái lập / nhất quán | Xem có phép kiểm tra tương ứng. “Robust” và “reproducible” có nghĩa khác nhau. |
| D03 | may potentially / could possibly / might perhaps / seems to suggest | có thể có khả năng / có lẽ có thể / dường như có thể / phần nào gợi ý rằng | Giữ đúng độ bất định. Phân biệt sự kiện quan sát với giả thuyết giải thích. |


Ví dụ “robust findings” cần hỏi các phân tích nào đã cho kết quả tương tự. Trong “robust standard errors”, hãy giữ nguyên thuật ngữ.

## Bảng tra cấu trúc câu và diễn giải y khoa

Kiểm tra căn cứ trước khi sửa kết luận. Tách lời thoại của trợ lý (F03) khỏi chỗ trống cần xác minh (F04). [8, 9, 12, 15]

| Mã | Tìm trong bản Anh | Tìm trong bản Việt | Cách rà |
| --- | --- | --- | --- |
| D01 | not only … but also / goes beyond / more than just / both … and | không chỉ … mà còn / vượt ra ngoài / còn hơn cả / vừa … vừa | Giữ nếu cấu trúc phân biệt hai chức năng. Bỏ cách nhấn mạnh dư thừa. |
| H02 | we observed that / it was found that / there was a rise in / we noted that | nghiên cứu ghi nhận rằng / kết quả cho thấy có / có sự gia tăng về / chúng tôi nhận thấy rằng | Khi có thể, cho biến làm chủ ngữ. Bảo toàn giới hạn phát hiện của phép đo. |
| I02 | significant / clinically meaningful / relevant / impactful | có ý nghĩa / có ý nghĩa lâm sàng / có giá trị / tạo tác động lớn | Ghi rõ thống kê hay lâm sàng. Đối chiếu hiệu số, khoảng tin cậy và tiêu chí. |
| I03 | no effect / no difference / equally effective / a trend toward significance | không có tác dụng / không khác biệt / hiệu quả tương đương / có xu hướng đạt ý nghĩa thống kê | Kiểm tra thiết kế, biên tương đương, ước lượng và độ bất định. Tránh diễn giải chỉ dựa vào p. |
| J01 | proves / drives / leads to / results in | chứng minh / thúc đẩy / dẫn đến / gây ra | Kiểm tra thiết kế và giả định nhân quả. Giữ nguyên nếu đúng phạm vi và có căn cứ. |
| J02 | predicts / independent predictor / predictive value / prognostic value | dự báo / yếu tố dự báo độc lập / giá trị dự báo / giá trị tiên lượng | Phân biệt liên quan đã hiệu chỉnh, mô hình dự báo và giá trị dự báo của xét nghiệm. |
| J04 | universally / across all populations / always / without exception | mang tính phổ quát / ở mọi quần thể / luôn luôn / không có ngoại lệ | Khôi phục giới hạn mẫu. Giữ “all” nếu đúng là toàn bộ người trong mẫu xác định. |
| K02 | ready for clinical use / clinically actionable / improves outcomes / outperforms | sẵn sàng ứng dụng lâm sàng / định hướng xử trí / cải thiện kết cục / vượt trội | Yêu cầu đúng bằng chứng cho từng khẳng định. Tách hiệu năng khỏi lợi ích điều trị. |
| E06 | further research is warranted / larger studies are needed / future perspectives / more work is required | cần nghiên cứu thêm / cần cỡ mẫu lớn hơn / triển vọng tương lai / cần tiếp tục làm rõ | Nêu chính xác lỗ hổng, thiết kế tiếp theo và giá trị của việc giải quyết nếu có cơ sở. |
| F03 | as an AI / here is the revised / would you like me to | với tư cách là AI / dưới đây là bản sửa / bạn có muốn tôi | Lược lời thoại ngoài bài. Giữ dữ liệu trích dẫn có chủ đích. |
| F04 | insert citation | bổ sung trích dẫn | Giữ dấu chờ và hỏi tác giả. Rà nguồn theo F05. |


Với cấu trúc có dấu …, tìm hai vế riêng. Chẳng hạn, tìm “không chỉ”, rồi đọc vế chứa “mà còn”. Đừng tự động thay mọi cụm khớp.

## Rà theo từng phần của bài báo

Tra hướng dẫn của tạp chí trước khi rút gọn tiêu đề, tiêu mục hoặc tóm tắt. Đối chiếu các yêu cầu báo cáo theo thiết kế nghiên cứu. [9–11, 14, 15]

| Phần | Việc cần làm | Câu hỏi kiểm tra |
| --- | --- | --- |
| Title<br>Tiêu đề | Bỏ các từ tán dương và tiêu đề phụ chung chung. Giữ đối tượng, biến chính và thiết kế khi cần. | “A new era in…” có che mất câu hỏi nghiên cứu? Tiêu đề có nói “predicts” khi bài chỉ xét liên quan? |
| Abstract<br>Tóm tắt | Rút câu dẫn để dành chỗ cho thiết kế, mẫu, kết cục chính, ước lượng và độ bất định. | Đối chiếu từng con số với bảng. Kết luận có bỏ cụm “in this cohort” hoặc “exploratory” không? |
| Introduction<br>Đặt vấn đề | Nêu tình huống lâm sàng, kiến thức đang thiếu và mục tiêu. Xóa lịch sử dài không phục vụ câu hỏi. | “Few studies” dựa vào tổng quan nào? Nếu thiếu bằng chứng, nêu câu hỏi cụ thể còn bỏ ngỏ. |
| Methods<br>Phương pháp | Thay “carefully” hoặc “theo quy trình nghiêm ngặt” bằng thao tác cụ thể đã thực hiện. | Còn đủ thông tin về chọn mẫu, thời điểm, cách đo, người đánh giá, làm mù, phân tích và dữ liệu thiếu? |
| Results<br>Kết quả | Trình bày phát hiện chính trước. Bỏ bình luận cảm tính và nguyên nhân suy đoán. Không đọc lại toàn bộ bảng. | Có báo cả kết cục bất lợi và kết quả chưa có ý nghĩa thống kê? Có nhầm bệnh nhân với tổn thương? |
| Discussion<br>Bàn luận | Đối chiếu nghiên cứu cụ thể. Tách phát hiện, giải thích, giới hạn và khả năng ứng dụng. | Một nguồn có thực sự hỗ trợ cả hai vế? Cơ chế nào đã đo, cơ chế nào mới là giả thuyết? |
| Conclusion<br>Kết luận | Trả lời đúng mục tiêu, giữ quần thể, thời điểm và mức độ chắc chắn. Bỏ lời kêu gọi chung. | Nếu chỉ còn câu này, độc giả có suy ra quan hệ nhân quả hoặc chỉ định điều trị quá mức không? |
| Tables, figures<br>Bảng, hình | So hai ngôn ngữ ở nhãn, đơn vị, chú thích, viết tắt và nhóm tham chiếu. | Mẫu số có thay đổi giữa các cột? Trục, màu, đơn vị và chú giải có khớp các nhóm và thời điểm không? |
| Back matter<br>Cuối bài | Đối chiếu tài liệu, nguồn kinh phí, xung đột lợi ích, đóng góp và khai báo AI với hồ sơ thật. | Còn [REF], DOI sai, câu của trợ lý hoặc tuyên bố mẫu chưa được tác giả xác nhận không? |


**Tra cứu.** Thử nghiệm ngẫu nhiên dùng CONSORT. Nghiên cứu quan sát tra STROBE, độ chính xác chẩn đoán tra STARD, dự báo tra TRIPOD+AI và tổng quan hệ thống tra PRISMA. Chọn thêm phần mở rộng nếu phù hợp. [11]

## Tình huống 1. Nhi khoa. Dự báo tái nhập viện sau đợt hen

**Mục tiêu.** Đánh giá khả năng phân biệt trẻ có và không tái nhập viện trong 30 ngày.

**Dữ kiện giả định.** Trong đoàn hệ hồi cứu tại một bệnh viện, 48/240 trẻ (20%) tái nhập viện trong 30 ngày sau khi xuất viện vì đợt hen. Nhóm nghiên cứu xây dựng và đánh giá mô hình trên cùng mẫu. Diện tích dưới đường cong ROC (AUC) là 0,78 (KTC 95% từ 0,69 đến 0,87). Chưa kiểm định nội bộ hay kiểm định ngoài, chưa đánh giá tác động lâm sàng.

### Bản tiếng Anh

**Trước sửa**  
Notably, our groundbreaking model is a strong predictor of 30-day readmission. Its AUC of 0.78 underscores its pivotal role in discharge decisions for all children with asthma.

**Kết quả**  
In this retrospective cohort at one hospital, 48 of 240 children (20%) were readmitted within 30 days of discharge after an asthma exacerbation. The apparent AUC in the development cohort was 0.78 (95% CI 0.69 to 0.87).

**Bàn luận**  
We did not perform internal or external validation or assess the model’s impact on discharge decisions.

**Kết luận**  
The apparent AUC of 0.78 in the development cohort may be optimistic. The model’s clinical usefulness remains uncertain.

### Bản tiếng Việt

**Trước sửa**  
Đáng chú ý, mô hình đột phá này dự báo rất tốt tái nhập viện trong 30 ngày. AUC 0,78 nhấn mạnh vai trò then chốt của mô hình khi quyết định xuất viện cho mọi trẻ mắc hen.

**Kết quả**  
Trong đoàn hệ hồi cứu tại một bệnh viện, 48/240 trẻ (20%) tái nhập viện trong 30 ngày sau khi xuất viện vì đợt hen. AUC biểu kiến trên mẫu xây dựng mô hình là 0,78 (KTC 95% từ 0,69 đến 0,87).

**Bàn luận**  
Chúng tôi chưa kiểm định nội bộ hay kiểm định ngoài và chưa đánh giá tác động của mô hình đến quyết định xuất viện.

**Kết luận**  
Trên mẫu xây dựng mô hình, AUC biểu kiến là 0,78 và có thể lạc quan. Lợi ích lâm sàng còn chưa rõ.

**Mã áp dụng.** A01, B01, B02, C04, I01, J02, J04, K02 và K03. Nếu thiếu số trẻ tái nhập viện, hỏi tác giả. Ví dụ này chưa có kiểm định nội bộ bằng bootstrap hoặc kiểm định chéo. [15, 20]

## Tình huống 2. Tim mạch. Hiệu quả điều trị theo giới

**Dữ kiện giả định.** Thử nghiệm ngẫu nhiên đánh giá chênh lệch huyết áp tâm thu ở tuần 12 giữa nhóm can thiệp và nhóm chứng. Phân tích tương tác theo giới được định trước.

Ở từng giới, lấy huyết áp trung bình của nhóm can thiệp trừ huyết áp trung bình của nhóm chứng. Số âm cho thấy huyết áp thấp hơn ở nhóm can thiệp. Ước lượng tương tác bằng hiệu quả ở nữ trừ hiệu quả ở nam.

| Đại lượng ở tuần 12 | Ước lượng (mmHg) | KTC 95% (mmHg) |
| --- | --- | --- |
| Nữ, can thiệp trừ chứng | −5,0 | −8,9 đến −1,1 |
| Nam, can thiệp trừ chứng | −2,0 | −5,9 đến 1,9 |
| Tương tác, nữ trừ nam | −3,0 | −8,5 đến 2,5 |


**Kiểm tra ví dụ.** Giả định hai ước lượng độc lập, cùng sai số chuẩn 2,0 mmHg. Sai số chuẩn của hiệu là √(2² + 2²) ≈ 2,83 mmHg. Kiểm định Wald hai phía cho p tương tác ≈ 0,29.

### Bản tiếng Anh

**Trước sửa**  
The treatment worked only in women.

**Kết quả**  
At week 12, the mean difference in systolic blood pressure between the intervention and control groups was −5.0 mmHg in women (95% CI −8.9 to −1.1) and −2.0 mmHg in men (95% CI −5.9 to 1.9). The difference in effects (women minus men) was −3.0 mmHg (95% CI −8.5 to 2.5, p for interaction = 0.29).

**Kết luận**  
The data did not establish that the treatment effect differed by sex.

### Bản tiếng Việt

**Trước sửa**  
Điều trị chỉ hiệu quả ở nữ.

**Kết quả**  
Ở tuần 12, chênh lệch huyết áp tâm thu trung bình giữa nhóm can thiệp và nhóm chứng là −5,0 mmHg ở nữ (KTC 95% từ −8,9 đến −1,1) và −2,0 mmHg ở nam (KTC 95% từ −5,9 đến 1,9). Chênh lệch hiệu quả giữa hai giới (nữ trừ nam) là −3,0 mmHg (KTC 95% từ −8,5 đến 2,5, p tương tác = 0,29).

**Kết luận**  
Chưa đủ bằng chứng để kết luận hiệu quả điều trị khác nhau theo giới.

**Mã áp dụng.** J05. Nếu thiếu kiểm định tương tác, giữ câu gốc và hỏi tác giả. Không suy ra p tương tác từ hai giá trị p riêng. [13, 21, 26]

## Tình huống 3. Dịch tễ học. Hiện mắc và mới mắc

**Mục tiêu.** Ước tính tỷ lệ thiếu máu ở thai phụ đến khám tại một cơ sở trong tháng khảo sát.

**Dữ kiện giả định.** Khảo sát cắt ngang tại một cơ sở. Ở lần khám đầu tiên trong tháng, 36/200 thai phụ đáp ứng tiêu chuẩn thiếu máu của nghiên cứu. KTC 95% tính theo Wilson. Không theo dõi ca mới và không có dữ liệu đại diện cho toàn tỉnh.

### Bản tiếng Anh

**Trước sửa**  
Our comprehensive study reveals an alarming incidence of anemia of 18% among all pregnant women in the province. This clearly calls for immediate changes in antenatal care.

**Kết quả**  
In this cross-sectional survey at one clinic, 36 of 200 pregnant women met the study criteria for anemia at their first visit during the survey month. The prevalence was 18% (95% Wilson CI 13.3%–23.9%).

**Bàn luận**  
The survey did not track new cases or assess changes to antenatal care. The sample was drawn from one clinic.

**Kết luận**  
Anemia prevalence was 18% (95% CI 13.3%–23.9%) among pregnant women surveyed at this clinic.

### Bản tiếng Việt

**Trước sửa**  
Nghiên cứu toàn diện này cho thấy tỷ lệ mới mắc thiếu máu đáng báo động là 18% ở toàn bộ thai phụ trong tỉnh. Điều đó cho thấy rõ cần thay đổi ngay việc chăm sóc trước sinh.

**Kết quả**  
Trong khảo sát cắt ngang tại một cơ sở, 36/200 thai phụ đáp ứng tiêu chuẩn thiếu máu của nghiên cứu ở lần khám đầu tiên trong tháng. Tỷ lệ hiện mắc là 18% (KTC 95% 13,3–23,9% theo phương pháp Wilson).

**Bàn luận**  
Khảo sát không theo dõi ca mắc mới và không đánh giá việc thay đổi chăm sóc trước sinh. Mẫu chỉ gồm thai phụ đến khám tại một cơ sở.

**Kết luận**  
Tỷ lệ hiện mắc thiếu máu là 18% (KTC 95% 13,3–23,9%) ở những thai phụ được khảo sát tại cơ sở này.

**Mã áp dụng.** B03, B04, I01, J04 và bảng nhóm L. Giữ 18%, bổ sung 36/200 và KTC 95% theo Wilson. Sửa tên chỉ số và giới hạn quần thể. Đề nghị tác giả bỏ khuyến cáo thiếu căn cứ. [9, 27]

**Nếu thiếu mô tả thiết kế.** Hỏi thời điểm lấy mẫu, tình trạng bệnh ban đầu và cách xác định ca mới. Giữ câu gốc trong bản làm việc đến khi phân biệt được mới mắc với hiện mắc.

## Phiếu kiểm trước khi gửi bài

Bản thảo ________________________    Phiên bản __________    Ngày __________

Người rà ________________________    Phần đã kiểm _______________________

**Quy ước.** Đánh dấu khi đã kiểm. Ghi “KAD” nếu mục không áp dụng. Chuyển mọi điểm còn nghi vấn xuống bảng cuối mục.

### Ngôn ngữ và lập luận

- [ ] Đã đọc các cụm tìm được trong ngữ cảnh và giữ lại từ chuyên môn cần thiết.
- [ ] Không còn lời dẫn thừa, lời khen thiếu căn cứ hoặc đoạn kết lặp ý.
- [ ] Chủ ngữ, mốc thời gian, vế so sánh và từ quy chiếu đều rõ.
- [ ] Mỗi câu khẳng định có nguồn hoặc dữ liệu hỗ trợ đúng phạm vi.
- [ ] Đã kiểm tra dấu câu, lời thoại lọt vào bài, ký hiệu thừa và ô chưa điền.


### Nội dung y khoa và bản dịch

- [ ] Đúng quần thể, đơn vị phân tích, nhóm đối chiếu, tiêu chí và thời điểm.
- [ ] Khớp các số đếm, tỷ lệ, dấu âm, bất đẳng thức, liều, đơn vị, KTC và giá trị p.
- [ ] Không lẫn liên quan, nhân quả, dự báo, chẩn đoán và lợi ích điều trị.
- [ ] Giữ đúng giới hạn của phát hiện, phủ định, kết quả bất định và dữ liệu thiếu.
- [ ] Tiêu đề, tóm tắt, bảng, hình và kết luận nhất quán trong cả hai ngôn ngữ.
- [ ] Đã đối chiếu nội dung trích dẫn, đạo đức nghiên cứu và khai báo AI khi áp dụng.
- [ ] Đã đối chiếu dấu thập phân và phân biệt tỷ lệ hiện mắc với tỷ lệ mới mắc.
- [ ] Mọi ước lượng phân nhóm và kết quả tương tác đều khớp phân tích gốc.


### Nhật ký quyết định

| Vị trí và mã | Gốc hoặc vấn đề | Xử lý và nguồn đối chiếu | Trạng thái |
| --- | --- | --- | --- |
| Ví dụ I01 | Bảng 2 ghi 12/60, tóm tắt ghi 12/65. | Xác minh số được đánh giá ở cùng mốc theo sơ đồ mẫu. | Chờ tác giả |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |


**Điểm dừng.** Chưa chốt bản gửi nếu còn bất đồng về số liệu, mức kết luận, nguồn, khai báo hoặc nội dung đạo đức. Gỡ nhận xét nội bộ sau khi tác giả đã giải quyết.

## Mẫu lệnh rà soát có thể dùng lại

Dùng mẫu dưới đây cùng bộ quy tắc. Chỉ đưa văn bản đã được phép xử lý vào công cụ phù hợp với yêu cầu bảo mật. Loại dữ liệu nhận dạng người bệnh. Đối với bản thảo phản biện, kiểm tra chính sách của tạp chí và quyền chia sẻ trước khi dùng AI. [10, 24]

### Nội dung có thể sao chép

**Vai trò.** Bạn là biên tập viên khoa học y học Anh–Việt. Áp dụng các quy tắc A01–L06 và bảng “Những điểm dễ đổi nghĩa khi dịch Anh – Việt” trong tài liệu kèm theo. Kiểm tra cách dùng “hiện mắc”, “mới mắc” và dấu thập phân trong từng bản. Giữ giọng của tác giả. Chỉ sửa lỗi có thể giải thích được. Không suy đoán tác giả có dùng AI hay không.

**Đầu vào.** Ngôn ngữ [EN, VI hoặc cả hai]. Phần bài [ghi rõ]. Thiết kế [nếu có]. Tạp chí [nếu có]. Dữ kiện, bảng và nguồn được phép đối chiếu [đính kèm]. Văn bản cần rà [dán ở cuối].

**Lượt 1.** Ghi lại các dữ kiện phải giữ. Kiểm tra số liệu, đơn vị, mẫu số, thời điểm, nhóm tham chiếu, mức bất định, từ phủ định, thuật ngữ và nguồn. Không đưa số liệu ví dụ trong tài liệu này vào bản thảo. Không tự tạo thông tin, trích dẫn, DOI hay phê duyệt.

**Lượt 2.** Đọc từng câu trong đoạn. Xét từ đệm, tính từ quảng bá, kết cấu rập khuôn, nhịp lặp, lỗi dịch sát, dấu câu và nội dung hội thoại. Chọn Lược, Sửa, Giữ hoặc Xác minh riêng cho từng ngôn ngữ. Không thay hàng loạt theo bảng tra.

**Lượt 3.** Kiểm tra mạch lập luận và mức độ khẳng định so với bằng chứng. Nếu hai ngôn ngữ mâu thuẫn, ghi rõ từng vị trí và hỏi tác giả. Khi chưa đủ dữ liệu, giữ nguyên câu đang chờ xác minh trong bản làm việc và ghi câu hỏi riêng.

**Đầu ra 1.** Lập bảng gồm vị trí, mã, nguyên văn, quyết định, đề xuất và lý do. Ưu tiên đưa các lỗi có thể thay đổi ý nghĩa y khoa lên đầu. Với quyết định Giữ, chỉ liệt kê các trường hợp dễ sửa nhầm.

**Đầu ra 2.** Viết lại từng đoạn bằng đúng ngôn ngữ đầu vào. Nếu có cả hai bản, trình bày riêng EN và VI. Giữ đúng trích dẫn, tên bảng, ký hiệu và cấu trúc do tạp chí yêu cầu. Không đưa chỉ dẫn trong ngoặc vuông sau mũi tên vào bài. Giữ trích dẫn số hợp lệ.

**Đầu ra 3.** Nêu các câu hỏi còn chờ tác giả, dữ kiện chưa thể kiểm tra và mọi khác biệt giữa hai bản. Nếu còn bất đồng nội dung, ghi rõ đây là bản làm việc. Chỉ xác nhận những đối chiếu đã thực hiện.

**Sau khi rà.** Theo ICMJE, mô tả việc dùng AI trong thư gửi tòa soạn và phần tương ứng của bản thảo. Hỗ trợ viết được nêu ở Lời cảm ơn (Acknowledgments). Dùng AI để thu thập, phân tích dữ liệu hoặc tạo hình được nêu ở Phương pháp (Methods). Nếu thực hiện cả hai, mô tả từng việc ở đúng mục và tuân thủ quy định của tạp chí. [9, 10, 25]

## Nguồn về văn phong và báo cáo y học

Bấm vào nhan đề để mở bài báo hoặc bản hướng dẫn. Các ví dụ là đề xuất của người biên soạn.

**[1]** Baron R. Science Editor, 2024. [AI Editing: Are We There Yet?](https://cse-scienceeditor.org/article/ai-editing-are-we-there-yet/) Mục AI Signature, kinh nghiệm biên tập bản thảo.

**[2]** Matsui K. Perspectives on Medical Education, 2025. [Delving Into PubMed Records: How AI-Influenced Vocabulary has Transformed Medical Writing since ChatGPT](https://pmc.ncbi.nlm.nih.gov/articles/PMC12679996/). Phụ lục 2 và 4, nguồn và tần suất từ. DOI 10.5334/pme.1929.

**[3]** Kobak D và cộng sự. Science Advances, 2025. [Delving into LLM-assisted writing in biomedical publications through excess vocabulary](https://doi.org/10.1126/sciadv.adt3813). Xem Discussion về giới hạn khi suy luận cho một bản thảo.

**[4]** Geng M, Trotta R. Findings of ACL, 2025. [Human-LLM Coevolution: Evidence from Academic Writing](https://aclanthology.org/2025.findings-acl.657/). Mục 4 và hình 5, thử nghiệm hạn chế từ khi hiệu đính tóm tắt.

**[5]** Principles of Scientific Writing. Hướng dẫn trực tuyến. [Avoiding clichés](https://morrison-lab.github.io/psw/chapters/avoid-cliches.html). Bảng 1 và mục 2.2. Tác giả công khai sử dụng AI để soạn chương này.

**[6]** Czuma P. BMJ Open, 2026. [Em-dash frequency in medRxiv preprints at the dawn of the large language model era: a preregistered cross-sectional study](https://doi.org/10.1136/bmjopen-2026-125368). Nghiên cứu cắt ngang. Dấu câu là tín hiệu ở cấp quần thể văn bản.

**[7]** Miletić F, Falk N. LREC, 2026. [What Are LLMs Doing to Scientific Communication? Measuring Changes in Writing Practices and Reading Experience](https://aclanthology.org/2026.lrec-1.142/). Từ vựng và cú pháp trong ngành xử lý ngôn ngữ tự nhiên.

**[8]** Peters U, Chin-Yee B. Royal Society Open Science, 2025. [Generalization bias in large language model summarization of scientific research](https://doi.org/10.1098/rsos.241776). Nguy cơ mất điều kiện giới hạn khi tóm tắt.

**[9]** ICMJE. Recommendations, phần IV.A. [Preparing a Manuscript for Submission to a Medical Journal](https://www.icmje.org/recommendations/browse/manuscript-preparation/preparing-for-submission.html). Cấu trúc bài, báo cáo thống kê, cách diễn giải và dẫn nguồn.

**[10]** ICMJE. Recommendations, phần V.A. [Use of AI by Authors](https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-authors.html). Trách nhiệm của tác giả. Xem thêm [25] về vị trí khai báo.

**[11]** EQUATOR Network. [Which reporting guideline should I use?](https://equator-network.org/about/which-reporting-guideline.html) Tra hướng dẫn báo cáo theo thiết kế và phần mở rộng liên quan.

**[12]** American Statistical Association, 2016. [Statement on Statistical Significance and P-Values](https://www.amstat.org/Asa/Files/pdfs/p-valuestatement.pdf). Độ lớn hiệu ứng và giới hạn của giá trị p.

**[13]** Altman DG, Bland JM. BMJ, 1995. [Absence of evidence is not evidence of absence](https://doi.org/10.1136/bmj.311.7003.485). Diễn giải kết quả chưa đủ bằng chứng.

**[14]** Bossuyt PM và cộng sự. BMJ, 2015. [STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies](https://doi.org/10.1136/bmj.h5527). Mục 12a, 12b và 24. Ngưỡng, chuẩn tham chiếu và độ bất định.

## Nguồn về diễn giải và phương pháp

**[15]** Collins GS và cộng sự. BMJ, 2024. [TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods](https://doi.org/10.1136/bmj-2023-078378). Đánh giá nội bộ và đánh giá ngoài, phân biệt và hiệu chuẩn.

**[16]** Minton TD. Keio Journal of Medicine, 2015. [In defense of the passive voice in medical writing](https://pubmed.ncbi.nlm.nih.gov/25754358/). Chọn thể câu theo thông tin cần nhấn mạnh.

**[17]** Leeflang MMG và cộng sự. Clinical Chemistry, 2008. [Bias in sensitivity and specificity caused by data-driven selection of optimal cutoff values: mechanisms, magnitude, and solutions](https://pubmed.ncbi.nlm.nih.gov/18258670/). K05. Sai lệch khi chọn và đánh giá ngưỡng trên cùng một mẫu.

**[18]** Nguyễn Thành Huy và cộng sự. Tạp chí Khoa học Trường Đại học Mở Hà Nội, 2026. [Phát hiện văn bản tạo sinh bởi trí tuệ nhân tạo trong đồ án tiếng Việt](https://jshou.edu.vn/houjs/article/view/1423). Chỉ dùng để nêu phạm vi dữ liệu tiếng Việt.

**[19]** Green DJ, Smith D, Whittle R. Heart, 2026. [Top 10 statistical pitfalls: a reviewer’s guide to avoiding common errors](https://pubmed.ncbi.nlm.nih.gov/40550638/). Ngôn ngữ nhân quả và lỗi diễn giải thường gặp.

**[20]** Efthimiou O và cộng sự. BMJ, 2024. [Developing clinical prediction models: a step-by-step guide](https://doi.org/10.1136/bmj-2023-078276). Khả năng phân biệt, hiệu chuẩn và ứng dụng vào quyết định lâm sàng.

**[21]** Altman DG, Bland JM. BMJ, 2003. [Interaction revisited: the difference between two estimates](https://doi.org/10.1136/bmj.326.7382.219). So sánh hiệu quả giữa các nhóm, tránh so từng p.

**[22]** Viera AJ. Southern Medical Journal, 2008. [Odds ratios and risk ratios: what’s the difference and why does it matter?](https://pubmed.ncbi.nlm.nih.gov/18580722/) Phân biệt OR và RR.

**[23]** Sutradhar R, Austin PC. Annals of Epidemiology, 2018. [Relative rates not relative risks: addressing a widespread misinterpretation of hazard ratios](https://pubmed.ncbi.nlm.nih.gov/29239842/). Tránh diễn giải HR thành nguy cơ tích lũy.

**[24]** ICMJE. Recommendations, phần V. [Use of Artificial Intelligence in Publishing](https://www.icmje.org/recommendations/browse/artificial-intelligence/). Tính bảo mật khi dùng công cụ AI và trách nhiệm của người phản biện.

**[25]** ICMJE. Recommendations, phần II.A.3–4. [Defining the Role of Authors and Contributors](https://www.icmje.org/recommendations/browse/roles-and-responsibilities/defining-the-role-of-authors-and-contributors.html). Lời cảm ơn, Phương pháp và thư gửi tòa soạn khi dùng AI.

**[26]** Hopewell S và cộng sự. BMJ, 2025. [CONSORT 2025 explanation and elaboration: updated guideline for reporting randomised trials](https://doi.org/10.1136/bmj-2024-081124). Báo cáo ước lượng tương tác và KTC khi phân tích phân nhóm.

**[27]** CDC. Principles of Epidemiology in Public Health Practice, ấn bản 3. [Lesson 3, Section 2. Morbidity Frequency Measures](https://stacks.cdc.gov/view/cdc/13178/cdc_13178_DS1.pdf#page=189). Phân biệt mới mắc, hiện mắc và mẫu số người-thời gian.

**[28]** BIPM. Hội nghị toàn thể về Cân đo, 2003. [Resolution 10 of the 22nd CGPM](https://www.bipm.org/en/-/resolution-cgpm-22-10). Dấu thập phân. Kiểm tra cách trình bày tạp chí yêu cầu.

Cập nhật ngày 28/12/2026. Kiểm tra hướng dẫn hiện hành của tạp chí khi nộp bài.
