# Rà văn phong, đề mục Chương 2 và 3 của `nhom08ML`

- **Cập nhật:** 23/12/2026 (Codex). **AI giữ:** đã đóng.
- **Trạng thái: ĐÃ XONG.** [Bảng đề xuất](../../ra_soat_20261223/de_xuat_van_phong_c2_c3.md) đã được duyệt trừ M05. Quyết định 5B thay C75.

## Việc tiếp theo
Đã xong phần biên tập. Xem [phiếu báo cáo](../bc-nhom08ML.md) để đọc duyệt bản in và chuẩn bị vấn đáp.

## Đã kiểm
- Đọc cả hai chương, đối chiếu 48 đề mục với nội dung và rà các dẫn chiếu trong toàn bài. Giữ nguyên cách chia và số mục.
- Đối chiếu 10 tên hiện tại và 92 câu, đoạn hoặc ô bảng với Word. Mỗi trích đoạn khớp nguyên văn tại đúng một vị trí trong hai chương. Đã kiểm trang in bằng PDF, thứ tự các dòng, chuỗi số, trích dẫn và dẫn chiếu trong từng cặp câu.
- Trước khi áp dụng, SHA-256 của bản gốc trùng với bản dùng để lập đề xuất. Sau khi áp dụng, Word và PDF ở gốc repo trùng từng byte với hai bản proof3 đã kiểm.
- Đã sửa 9 tên mục, giữ M05 theo tên gốc. Áp dụng 91 dòng câu văn (C88 làm rõ bước MinMaxScaler), bỏ giả thuyết ở C75 theo 5B. Bổ sung dòng Codex trong Bảng B.1. Mở đầu, Chương 1 và Kết luận giữ nguyên nội dung.
- N01 nêu rõ A có 22 cây và B giữ 18 cây chung. N02 giữ trung vị lượng mưa của rice, bỏ nguyên nhân thiếu căn cứ. N03 so thời gian truy vấn thực đo. N04 chỉ nêu kết quả về thang đo và chọn đặc trưng, bỏ giả thuyết đóng góp ngang nhau.
- Word xuất 84 trang PDF. Chương 2 ở tr. 20–32, Chương 3 ở tr. 33–66, Kết luận ở tr. 67, khai báo AI ở tr. 71. Đã kiểm 146/146 dẫn trang, 24 công thức, 27 hình, 40 bảng. Bảng 3.11 nằm trọn tr. 48.

## Chưa kiểm
Chưa in trên giấy. Đợt này đối chiếu trên kết quả đã lưu, không chạy lại notebook hay huấn luyện lại.

## Phiếu gốc trước khi duyệt (lưu để tra cứu)
Đọc Chương 2 và Chương 3 trong `nhom08ML.docx` (bản 23/12, đã sửa nội dung và bố cục), đề xuất sửa **câu văn, tên đề mục, tên tiểu mục và cách chia tiểu mục**. Mục lục sinh từ đề mục nên không cần đề xuất riêng.

**Chỉ đề xuất, không sửa báo cáo.** Người dùng duyệt từng dòng trong bảng, sau đó mới đưa vào `nhom08ML.docx`.

Tìm các loại sau (quy ước đầy đủ ở [AGENTS.md](../../../AGENTS.md)):
1. Câu rào đón khi kết quả đã rõ; câu phủ định thừa; câu khuôn mẫu, từ sáo, từ nối lặp.
2. Câu dài nhiều mệnh đề khó đọc khi in; câu tối nghĩa; đoạn chỉ đọc lại số trong bảng.
3. Thuật ngữ lệch quy ước, một khái niệm gọi bằng nhiều tên.
4. Lỗi chính tả, dấu câu, viết hoa, cách ghi số.
5. Đề mục quá dài, không khớp nội dung bên dưới, hoặc các đề mục cùng cấp đặt tên không cùng kiểu.

## Không được đề xuất đổi
- Số liệu, đơn vị, công thức, trích dẫn `[n]`, tên cột dữ liệu. Số mục, số bảng, số hình chỉ đổi khi đề xuất gộp, tách hoặc chuyển tiểu mục.
- Ý nghĩa kết luận. Giữ "thu hẹp chênh lệch train–kiểm định", không đổi thành "giảm quá khớp". Giữ các câu nêu giới hạn thật (dữ liệu bán tổng hợp, test đã từng xem, giả thuyết chưa kiểm chứng).
- Chương 1, Mở đầu, Kết luận, Phụ lục: ngoài phạm vi.

Bố cục hiện tại đã được người dùng duyệt ngày 23/12 (bảng E trong [loi_chuong2_3.md](../../ra_soat_20261223/loi_chuong2_3.md)). Đề xuất đổi bố cục phải nêu lý do và các chỗ dẫn "mục x.y" bị ảnh hưởng trong toàn bài.

Thấy lỗi nội dung thì ghi vào mục riêng "Nghi vấn nội dung", không tự viết lại.

## Đầu ra
Một tệp `docs/ra_soat_20261223/de_xuat_van_phong_c2_c3.md` gồm hai bảng:
- **Bảng 1, đề mục:** mã | số mục | tên hiện tại | tên đề xuất | lý do | chỗ dẫn chiếu cần sửa theo.
- **Bảng 2, câu văn:** mã | mục và trang | câu gốc (chép nguyên văn) | câu đề xuất | lý do ngắn.

Xếp theo thứ tự trong bài. Chỉ đưa chỗ thật sự cần sửa.

**Xong khi:** đã đọc hết hai chương; mỗi câu gốc tìm thấy nguyên văn trong docx; câu đề xuất giữ đúng mọi con số; tệp này và bảng ở [README.md](../README.md) đã cập nhật.

## Lịch sử
- 23/12/2026, Claude Code: rà nội dung hai chương, lập danh sách lỗi và phiếu này.
- 23/12/2026, Claude Code: sửa xong nội dung và bố cục, mở phiếu. Người dùng chốt: Codex đề xuất cả câu văn, đề mục, tiểu mục; người dùng duyệt.
- 23/12/2026: tạm dừng để thử bộ B 22 cây; người dùng chốt giữ 18 cây, mở lại. Báo cáo không đổi.
- 23/12/2026, Claude Code: đọc lại Mở đầu, Chương 2, Chương 3 và Kết luận bản cuối, không thấy lỗi nội dung cần sửa thêm; báo cáo không đổi.
- 23/12/2026, Codex: đọc Chương 2–3 (tr. 20–64), đối chiếu bố cục với bảng E và rà dẫn chiếu toàn bài. Giữ cách chia và số mục.
- 23/12/2026, Codex: lập hai bảng, rà chéo nghĩa chuyên môn, kiểm nguyên văn, trang và số liệu trong từng cặp câu. Bàn giao để người dùng duyệt, chưa sửa báo cáo.
- 23/12/2026, người dùng: giữ nguyên tên Chương 3 (bỏ M05), thực hiện các đề xuất còn lại và hỏi trước những chỗ quan trọng. Codex đã hỏi về cách thực hiện và N01–N04.
- 23/12/2026, Codex: nhận 1A, 2A, 3A, 4A, 5B. Đã sao lưu Word, PDF và bảng đề xuất trong `backups/van_phong_20261223_224816/`, đối chiếu SHA-256 của hai bản sao với tệp gốc.
- 23/12/2026, Codex: hoàn thành biên tập, kiểm tra chéo số liệu với lần 09, xuất PDF bằng Microsoft Word và rà trình bày. Đã cập nhật tệp chính và đóng phiếu.
