# QA đợt 4: bản sau khi cắt (nhom08m_4c.pdf, 61 trang PDF, trang in 1–51)

Người kiểm: giảng viên phản biện / QA in quyển (chỉ đọc). Ngày 30/11/2026.
Đối chiếu: ML_text_v7 (trước cắt) ↔ ML_text_v8 (sau cắt), ops.json (79 thao tác), render toàn bộ 61 trang (sheet_*.png).

**Kết luận: KHÔNG có lỗi chặn in. Có thể in sau khi áp dụng 3 sửa "Nên sửa" (đều là câu chữ, không làm đổi trang).**

## 1. Kiểm bằng script
- **Số liệu** (numdiff, bỏ số hình/bảng/mục, số trang): không có con số nào **mới hoặc bị đổi** trong v8. Các số chỉ còn ở v7 đều thuộc nội dung đã cắt có chủ đích: 50,548/36,852/53,419/37,682 (ví dụ StandardScaler, B10), 0,01634 (R2), 0,71 và 41% (MI của pH, đã xóa đoạn; Bảng 3.14 vẫn có 0,709), 0,2 (R13). Con số 0,00200 mới đưa vào 3.4.4 (R9) có sẵn ở v7: 0,99566 − 0,99365 = 0,00201 theo số làm tròn, khớp với số chưa làm tròn.
- **Đánh số và dẫn chiếu**: Hình 1.1–3.13 và Bảng 1.1–3.20, A.1, B.1 liên tục, không trùng số. Mọi "Hình/Bảng x.y" đều trỏ tới tên hình/bảng có thật; mọi "mục x.y.z" đều có đề mục. Danh mục hình, danh mục bảng và mục lục khớp nguyên văn và đúng số trang (đã kiểm tự động). Không còn chỗ nào nhắc Bảng 2.6, mục 3.1.3 hay Hình/Bảng cũ đã xóa. Các tham chiếu mới thêm trỏ đúng: R21 → 3.4.5, R4 → 2.5.1, R26 → 2.2.3, B14 → 3.4.4, B15 → Bảng 3.5 và 3.7, R2 → 3.3.1.
- **Bảng 2.3**: còn 3 cột; đơn vị nằm trong cột Ý nghĩa (°C, %, mm), N/P/K không có đơn vị, pH "không có đơn vị". Khớp với câu dẫn ở 2.2.2 và với phần Kết luận.
- **Quy ước**: không còn "cải tiến", không có "k=" viết liền, không có tên nội bộ (Rxx/Bxx, dot, v7). "CV" chỉ có trong tiêu đề cột (Bảng 3.5, 3.15) và trong tên GridSearchCV.

## 2. Thông tin quan trọng còn đủ
Các nội dung sau vẫn còn: lớp nhỏ của B (3.1.1, 3.2.1, 3.3.3, Kết luận); tập test đã được xem trong quá trình phát triển (3.3.2, 3.6, Kết luận); B trùng 88% đầu vào với A (3.2.4, Kết luận); McNemar p ≈ 0,008 / 0,065 (3.4.6, Kết luận); cặp rice–jute (3.3.3, 3.4.1, 3.4.6, 3.6); mức tăng lạc quan và cần nested CV (3.4.4); η² và độ tách lớp (3.4.6); bước kiểm tra train/test không có nhóm chung (2.2.4).
Mất một chi tiết nhỏ: câu nói rõ giá trị p được tính bổ sung ngoài notebook (B22). Phụ lục B vẫn có ý này, nên chỉ xếp vào mức Tùy chọn (sửa số 5).

## 3. Bố cục in (render 61 trang)
- Không có trang trắng bất thường; không có hình hoặc bảng bị cắt; không có đề mục mồ côi ở cuối trang.
- Bảng 2.2 (tr. 15→16), Bảng 3.5 (27→28), Bảng 3.13 (35→36), Bảng 3.15 (37→38) khi sang trang đều lặp dòng tiêu đề.
- Có 4 trang để trống khoảng 165–200 pt ở cuối, do hình hoặc bảng lớn bị đẩy sang trang sau: tr. in 14 (trước Bảng 2.1), 23 (trước Bảng 3.2), 30 (trước Hình 3.6), 32 (trước Hình 3.7). Mức này chấp nhận được. Tùy chọn: ở tr. 14, đưa đoạn "Mục tiêu và chỉ số theo dõi được nêu ở Bảng 2.1…" lên trước bảng.

## Chặn in
Không có.

## Nên sửa
1. **Tr. 22, mục 3.1.2**: câu "…chạy lại notebook cho mọi chỉ số kiểm định chéo và test trùng khớp…" sai ngữ pháp: "cho" bị đọc thành "đưa lại". Đề xuất: "khi chạy lại notebook, mọi chỉ số … đều trùng khớp với kết quả đã lưu". (sua.json #1)
2. **Tr. 15, mục 2.2.1**: "(đã đối chiếu mã băm SHA-256) [10]" không nói đối chiếu với cái gì. Đề xuất: "[10]; mã băm SHA-256 của hai tệp nhóm sử dụng khớp với tệp tại kho này." (#2)
3. **Tr. 23, mục 3.2.1**: câu mở mục ghép hai ý không liên quan (A cân bằng; B có Hình 3.1) bằng dấu ";". Đề xuất tách thành hai câu như trong #3.
4. **Tr. i, Lời cảm ơn** (có từ trước, không do cắt): dưới "Nhóm sinh viên thực hiện" chỉ ghi tên Nông Hữu Thịnh. Cần thêm Nguyễn Quang Minh, hoặc bỏ tên để ký tay.

## Tùy chọn
5. **Tr. 41, mục 3.4.6**: nêu lại nguồn của p (#5).
6. **Tr. 34, mục 3.4.1**: thêm "cũng là" vào câu "đó là Điều chỉnh-7 (mục 3.4.4), mô hình KNN cuối…" để câu chặt hơn (#4).
7. **Tr. 35, mục 3.4.2**: Hình 3.8 chỉ vẽ cho A, trong khi Bảng 3.13 có cả B. Nên ghi rõ "đủ chín giá trị trên A có ở Hình 3.8" (#6).
8. **Tr. 26**: câu "Vì vậy, các điểm K cao… được giữ lại vì chúng…" dùng "vì" hai lần. Có thể bỏ "Vì vậy,".
9. **Tr. 16, mục 2.2.3**: trong câu văn viết "ph thuộc [0,14]". Theo quy ước nên viết "pH" (tên cột "ph" chỉ dùng trong bảng).
