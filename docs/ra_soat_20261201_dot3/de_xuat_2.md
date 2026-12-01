# Rà giọng AI: Chương 3, Kết luận, Phụ lục (biên tập viên 2)

Đã đọc toàn văn từ trang in 30 đến 64, đối chiếu với `ung_vien.json` (khoảng 130 câu ứng viên trong phạm vi này). Mọi trường "goc" đã được kiểm bằng script và xuất hiện đúng 1 lần trong văn bản Word (python-docx, gồm thân bài và các bảng).

## Thống kê đề xuất (14 câu)

| Loại | Số câu | Trang |
|---|---|---|
| rao_don | 7 | 33 (×3), 39, 48, 54 (×2) |
| giong_ai | 6 | 34, 37, 44, 49, 54, 64 |
| phu_dinh | 1 | 54 |

Kết luận (trang 60): không đề xuất sửa. Văn bản vẫn vừa 1 trang.

## Lưu ý kỹ thuật cho điều phối viên

- Trong Word, "Ban đầu-7/Điều chỉnh-7…" dùng `<w:noBreakHyphen/>`. python-docx đọc ký tự này thành "-", còn `ung_vien.json` bỏ mất nó ("Ban đầu7"). Không câu đề xuất nào chứa tên biến thể, nên việc áp script không bị ảnh hưởng.
- Các đoạn "goc" ở trang 37, 39, 48 và 54 là đoạn trích giữa câu: script cần thay chuỗi con, không thay cả đoạn văn.

## Câu không chắc (điều phối viên quyết định)

1. Trang 33, "Rainfall … nên có thể mang thông tin bổ sung": khi đọc đến đây, "có thể" là suy luận thật (tương quan yếu chưa chứng minh được có thông tin). Lý do bỏ: MI ở Bảng 3.17 xác nhận rainfall xếp hạng 3. Nếu muốn giữ mạch lập luận theo trình tự thì giữ nguyên.
2. Trang 39, "Decision Tree có dấu hiệu quá khớp": bỏ "có dấu hiệu" khiến câu khẳng định mạnh hơn. Trên A, mức chênh 0,01252 nhỏ hơn mức chênh của KNN (0,0163), nhưng KNN được giải thích bằng trọng số distance. Nếu thấy khẳng định quá khớp trên A là quá mạnh thì dùng phương án: "Decision Tree quá khớp rõ nhất trên B, …; trên A, chênh lệch là 0,01252."
3. Trang 54, "gần như độc lập" → "tương quan yếu": câu mới chính xác hơn, vì tương quan thấp không chứng minh được độc lập. Tuy vậy, câu gốc cố ý nối sang giả định độc lập của NB. Vế "phù hợp với giả định độc lập có điều kiện" vẫn được giữ.

## Đã cân nhắc nhưng GIỮ (lý do)

- Trang 30, "F1 … thay đổi đáng kể khi chỉ một mẫu bị dự đoán sai": giới hạn thật của lớp có 3–5 mẫu.
- Trang 30, "chỉ thời gian đo thay đổi theo máy": nêu đúng ngoại lệ.
- Trang 35, "rice và jute có gần như cùng khoảng N…": mô tả khoảng giá trị, đây là xấp xỉ thật. "lượng mưa chỉ tách một phần": kết quả thật.
- Trang 35, "Như vậy, B gần như là một tập con của A": mức trùng là 88%, không phải 100%, nên "gần như" đúng nghĩa.
- Trang 35, "Kết quả cao hơn trên B một phần do…": quan hệ nhân quả chưa kiểm chứng, nên giữ mức "một phần".
- Trang 37, "Lưới … chỉ ở mức đối chứng": nêu phạm vi thật.
- Trang 38, "chỉ 0,31221", "năm tầng không đủ để cô lập từng lớp", "ràng buộc này không có tác dụng": kết quả âm tính thật.
- Trang 38, "Random Forest gần như không đổi theo lưới": có số định lượng đi kèm (0,00003; 0,00149).
- Trang 39–40, "Decision Tree … không nhất quán qua các fold", "điểm test bằng 1 chỉ phản ánh tập test này": giới hạn thật.
- Trang 40, "điểm test có thể cao hơn hiệu quả thực": khả năng thật (tập test đã xem). Bảng 3.24 cũng giữ ý này.
- Trang 40, "bảng chỉ dùng để so sánh tương đối"; trang 52, "chỉ có ý nghĩa so sánh tương đối": giới hạn thật của phép so sánh.
- Trang 43, "chưa dùng để xếp hạng mô hình": giới hạn thật, vì số lỗi nhỏ.
- Trang 44–45, các chữ "chỉ" trong phân tích precision/recall: nêu đúng phạm vi lỗi.
- Trang 46, "vùng lân cận của các lớp nhỏ chưa được bao phủ đầy đủ": giải thích hạn chế.
- Trang 47, Bảng 3.15 "có thể làm loãng khoảng cách", "Cấu hình láng giềng chưa phù hợp": đây là giả thuyết hạn chế trước thí nghiệm. Kết quả sau đó trái chiều giữa A và B, nên "có thể" đúng.
- Trang 50–51, "mức tăng này không thể âm", "giả thuyết này chưa được kiểm chứng riêng", "đặc trưng bị loại có thể khác nhau giữa các fold": giới hạn thật.
- Trang 51–52, "thêm dữ liệu cùng phân bố khó nâng điểm đáng kể", "bổ sung dữ liệu có thể còn cải thiện kết quả": dự báo chưa kiểm chứng.
- Trang 52, "gần như trùng ở 1.083 mẫu … chỉ khoảng 0,0004": có định lượng.
- Trang 53, "KNN tối ưu không vượt mô hình cơ sở Gaussian NB": kết quả âm tính chính.
- Trang 54, "chưa được kiểm chứng bằng thí nghiệm riêng", "chưa có ý nghĩa ở mức 0,05": giới hạn thật.
- Trang 55, "không phải xác suất canh tác thành công": cảnh báo diễn giải quan trọng, khớp với Bảng 3.24. "(có thể bỏ qua)": tùy chọn thật của pipeline.
- Trang 58–59, mọi phủ định và "có thể" trong Bảng 3.24 và mục 3.6.1 (mức sàn "không được đoán"): hạn chế thật hoặc định nghĩa baseline.
- Trang 59, mục 3.7 "không cải thiện cấu hình đã tối ưu": kết quả âm tính.
- Trang 60, Kết luận, "chỉ có ích với cấu hình ban đầu trên B" và "hai bộ không phải hai bằng chứng độc lập": giới hạn thật. Không sửa, để giữ độ dài 1 trang.
- Phụ lục A, Bảng B.1: văn phong liệt kê, không có lỗi.
