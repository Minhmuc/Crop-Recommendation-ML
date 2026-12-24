# Danh sách sửa đã áp dụng vào baocaoML-v1 (24/12/2026)

Tất cả mục "CHƯA sửa vào Word" dưới đây **đã áp dụng** bằng `docs/scripts_bao_cao/nhom08ML/sua_v1.py`. Giữ lại để tra cứu.

- Hai đề xuất ở mục 2.2.1 và 3.4.2: bỏ, trả lời miệng khi được hỏi.
- Bảng B.1, dòng Codex: nên ghi thêm "một số câu ở Chương 1, Kết luận và danh mục tài liệu tham khảo", làm cùng lần sửa đó.
- **Tên mục Chương 1, người dùng đã duyệt 24/12/2026, CHƯA sửa vào Word** (làm cùng lần sửa đó; giữ số mục, cập nhật mục lục):
  - 1.3 → Khái niệm và kỹ thuật tiền xử lý dữ liệu
  - 1.3.1 → Các vấn đề về chất lượng dữ liệu
  - 1.3.4 → Khái niệm lựa chọn đặc trưng và rò rỉ dữ liệu
  - 1.4 → Nguyên lý học từ dữ liệu và khả năng tổng quát hóa
  - 1.5 → Nguyên lý của ba mô hình phân loại đối chiếu
  - 1.6 → Cơ sở đánh giá mô hình phân loại
  - 1.6.2 → Kiểm định chéo và tìm kiếm lưới
  - 1.7 → Khái quát về quy trình học máy
  - 3.1.2 → Môi trường thực nghiệm (bỏ "và khả năng tái lập")
  - Toàn bài thay "tái lập" bằng "chạy lại", chỉ để trong nội dung, không đưa vào tên mục. Mục 1.7: "Tái lập thí nghiệm đòi hỏi lưu dữ liệu, mã…" → "Để chạy lại thí nghiệm và thu được kết quả tương đương, cần lưu dữ liệu, mã…". Mục 1.8: "yêu cầu tái lập thí nghiệm" → "yêu cầu chạy lại thí nghiệm".
  - Bỏ câu cuối mục 1.5.3 "Đề tài đánh giá Random Forest trên cùng năm fold…" (trùng ý 2.5.1).
- **Hình 3.2, 3.3 (tr. 35), người dùng đã duyệt 24/12/2026, CHƯA sửa vào Word** (làm cùng lần sửa đó). Hình đã vẽ sẵn từ tập train lần 09 bằng `docs/scripts_bao_cao/nhom08ML/ve_phan_bo_AB.py`:
  - Hình 3.2: *Phân bố bảy đặc trưng trên tập train A* → `docs/hinh_bao_cao/nhom08ML/phan_bo_A.png`
  - Hình 3.3: *Phân bố bảy đặc trưng trên tập train B* → `docs/hinh_bao_cao/nhom08ML/phan_bo_B.png`
  - Mục 3.2.2: sửa câu dẫn; gộp hai đoạn nhận xét A dưới Hình 3.2 (đổi "Hình 3.3" thành "Hình 3.2" ở câu độ ẩm); đoạn nhận xét B dẫn tới Hình 3.3. Cập nhật danh mục hình, kiểm lại dàn trang 34–38.
- **Bảng 3.6 (tr. 42), người dùng đã duyệt 24/12/2026, CHƯA sửa vào Word** (làm cùng lần sửa đó). Giữ 6 cột, giữ số liệu và dấu gạch chéo:
  - Tên: *Bốn chỉ số trung bình qua năm fold trên phần train và phần kiểm định* (cập nhật danh mục bảng)
  - Bốn cột chỉ số thêm dòng thứ hai ở tiêu đề: "Train / Kiểm định"
  - Câu dẫn: "Bảng 3.6 ghi đủ bốn chỉ số của kiểm định chéo, lấy trung bình qua năm fold. Trong mỗi ô, số trước là điểm trên phần train, số sau là điểm trên phần kiểm định."
- **Mục 3.3.4 (tr. 47–51), người dùng đã duyệt 24/12/2026, CHƯA sửa vào Word** (làm cùng lần sửa đó). Số liệu đã đối chiếu, giữ nguyên:
  - Tr. 48, Hình 3.8 và Bảng 3.11 sát nhau: chuyển hai câu "Theo Bảng 3.11, rice là lớp duy nhất… chỉ KNN mắc lỗi ở lớp pigeonpeas." xuống giữa hình và bảng; phần còn lại của đoạn đó giữ ở tr. 47. Thu nhẹ Hình 3.8, cho dòng "Tổng (… mẫu test)" nằm trên một dòng để vừa trang.
  - Tr. 49 trống khoảng 1/3: đưa Hình 3.9 lên ngay sau đoạn "Trên B (Hình 3.9), lỗi của KNN…".
  - Câu giới thiệu chia theo huyện: "…năm fold của tập train B được chia lại theo 31 huyện, sao cho mọi mẫu của một huyện nằm trong cùng một fold (mục 2.5.2), giữ nguyên cấu hình đã chọn."
- **Bảng 3.15 (mục 3.4.2), người dùng đã duyệt 24/12/2026, CHƯA sửa vào Word** (làm cùng lần sửa đó). Giữ số liệu và các cột:
  - Tên: *F1 macro (%) kiểm định chéo cao nhất của các cấu hình KNN, xét theo từng yếu tố* (cập nhật danh mục bảng)
  - Thay cả đoạn dẫn "Không gian 162 cấu hình… cấu hình được chọn." bằng: "Nhóm chấm điểm đủ 162 cấu hình ở Bảng 2.4, mỗi cấu hình là một tổ hợp của bốn yếu tố: số láng giềng k, khoảng cách, trọng số và thang đo. Điểm của một cấu hình là F1 macro trung bình qua năm fold. Bảng 3.15 tóm tắt kết quả theo từng yếu tố: mỗi dòng giữ cố định một giá trị, chẳng hạn k = 5, rồi lấy điểm cao nhất trong các cấu hình được xét chọn có giá trị đó. Với k, bảng trình bày bốn giá trị tiêu biểu. Điểm cao nhất được lấy riêng ở từng cột, nên cột cuối có thể khác trung bình cộng của hai cột A và B. Hai dòng trọng số so sánh trên cùng cấu hình được chọn."
- **Bỏ Bảng 3.19 (mục 3.4.4), người dùng đã duyệt 24/12/2026, CHƯA sửa vào Word** (làm cùng lần sửa đó). Sáu số trong bảng đã có đủ ở phần chữ:
  - Xóa bảng và tên bảng; "(Bảng 3.18, Bảng 3.19)" → "(Bảng 3.18)".
  - Đánh số lại Bảng 3.20–3.24 thành 3.19–3.23: tên bảng, danh mục bảng, câu dẫn ở 3.4.5, 3.5, 3.6 và Bảng A.1 (dẫn Bảng 3.22 → 3.21). Các mục khác trong danh sách này ghi theo số bảng cũ, đều nhỏ hơn 3.19 nên không đổi.
  - README gốc mục 13: Bảng 3.20–3.21 → 3.19–3.20, 3.23 → 3.22, 3.24 → 3.23. Dò lại toàn bộ dẫn chiếu bằng script sau khi sửa.
- **Bảng 2.5 (tr. 29), người dùng đã duyệt 24/12/2026, CHƯA sửa vào Word** (làm cùng lần sửa đó). Mỗi dòng một siêu tham số; gộp dọc ô mô hình và ô số cấu hình:

  Tên: *Bảng 2.5: Các siêu tham số được thử của mô hình đối chiếu* (cập nhật danh mục bảng)

  | Mô hình | Siêu tham số | Ý nghĩa | Giá trị thử | Số cấu hình |
  |---|---|---|---|---|
  | Gaussian NB | var_smoothing | Mức làm trơn phương sai | 10⁻¹¹; 10⁻⁹; 10⁻⁷ | 3 |
  | Decision Tree | max_depth | Độ sâu tối đa của cây | 5; 10; không giới hạn | 3 × 2 = 6 |
  | (gộp) | min_samples_leaf | Số mẫu tối thiểu ở mỗi lá | 1; 3 | (gộp) |
  | Random Forest | max_depth | Độ sâu tối đa của mỗi cây | 10; không giới hạn | 2 × 2 = 4 |
  | (gộp) | min_samples_leaf | Số mẫu tối thiểu ở mỗi lá | 1; 2 | (gộp) |

  - Mục 2.4: thêm câu "Dữ liệu đầu vào của Gaussian NB được chuẩn hóa bằng StandardScaler."; sửa câu dẫn "Vai trò và lưới tham số… nằm ở Bảng 2.5" cho khớp tên bảng mới.
  - Mục 1.7: "Khi cố định hạt giống" → "Khi cố định seed", không giải thích thêm (người dùng chốt: toàn bài dùng "seed"). Giữ `var_smoothing`, `StandardScaler`, "seed 42" ở các chỗ khác.

