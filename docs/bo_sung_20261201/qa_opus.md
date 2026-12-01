# QA phần bổ sung (b4) – giảng viên phản biện/kiểm định số liệu

Trang = trang in (PDF − 11).

## Phải sửa
1. **tr.47 (dẫn chiếu sai do đánh số lại):** "Tên gọi các biến thể KNN dùng trong mục 3.4 được giải thích ở Bảng 3.11." Bảng 3.11 hiện là "Những cặp nhãn KNN dự đoán sai"; bảng tên gọi là 3.14. Số cũ còn đúng ở bao_cao.txt (khi đó là 3.11). → "…ở Bảng 3.14."
2. **tr.45:** "…(precision 0,952); ba lớp này không xuất hiện ở Bảng 3.12." Thực tế blackgram có dòng trong Bảng 3.12 (KNN 0, DT 4, RF 1). → "cotton và kidneybeans không có trong phần A của Bảng 3.12, còn blackgram có 0 lỗi KNN ở bảng đó."
3. **tr.19, công thức (1.16):** "p = min(1,2∑…)". Văn bản dùng dấu phẩy thập phân ("0,5"), nên dễ đọc thành 1,2. → viết "min(1; 2∑…)".
4. **Ba danh sách "hạn chế quan trọng nhất" mâu thuẫn nhau:** tr.61 ghi "Hai hạn chế đầu" (B trùng 88% và hồ sơ B chưa rõ); tr.62 (3.7) ghi B trùng, test đã dùng và "các lớp tách nhau rất rõ" (ý này không có trong Bảng 3.24); tr.63 (KẾT LUẬN) ghi B trùng và test đã dùng. → Chọn một bộ thống nhất, ví dụ câu sau Bảng 3.24: "Hai hạn chế ảnh hưởng nhiều nhất là B trùng 88% đầu vào với A và tập test đã được xem trong quá trình phát triển"; ở 3.7 bỏ "các lớp tách nhau rất rõ" (hoặc thêm ý này thành một dòng của Bảng 3.24).

## Nên sửa
5. **tr.36:** "Mẫu rice … rơi vào vùng của jute trên cả năm đặc trưng này". Có 2/4 mẫu lượng mưa 200,83 và 200,91 mm, vượt cận trên của jute trên tập train (199,8 mm), nguồn test_predictions.csv + split.json. → "…có N, P, K, độ ẩm trong khoảng của jute và lượng mưa 186,8–200,9 mm, trong hoặc sát cận trên của jute."
6. **tr.39 và tr.60:** "bỏ phiếu của 200 cây" mâu thuẫn với (1.11) (scikit-learn lấy trung bình xác suất). Bằng chứng từ RandomForest_search.joblib của B: chỉ 31–46/200 cây xếp bốn mẫu jackfruit vào arecanut, xác suất trung bình của jackfruit là 0,53–0,67. → "lấy trung bình xác suất của 200 cây (chỉ 31–46 cây xếp các mẫu này vào arecanut)".
7. **tr.60:** "Decision Tree yếu nhất trên B (…độ lệch chuẩn kiểm định chéo 0,01165) vì cách một cây đơn đặt ranh giới…". Phân tích nút chỉ giải thích lỗi trên test, chưa giải thích độ lệch chuẩn CV. Tách hai ý: bỏ cụm độ lệch chuẩn khỏi mệnh đề "vì". Ngoài ra, "ngưỡng học từ khoảng 20 mẫu" chưa đúng: nút có 38 mẫu → "học từ 38 mẫu tại nút (khoảng 20 mẫu mỗi lớp)".
8. **Trùng lặp:** đoạn Prity/Mancer ở tr.3 gần như lặp lại đoạn trước Bảng 3.10 (tr.41) → rút gọn tr.41 thành "đối chiếu với hai nghiên cứu ở mục 1.1.3 [4], [5]". Câu mở 3.6.1 lặp ý "điểm 97–100%" ở cuối 3.4.6 → thêm dẫn chiếu qua lại.
9. **Lỗi nhỏ:** η² (1.17) chưa có nguồn trích dẫn. tr.18 câu thiếu từ nối: "Tập test … sau khi chốt cấu hình đóng vai trò…" → thêm "nên". tr.39 viết "không quá 1,4 điểm", trong khi DT A chênh 1,405 → sửa thành "khoảng 1,4".

## Đã kiểm, không có lỗi
- Công thức (1.4)–(1.15), (1.17) và Gaussian/var_smoothing; RF √d→2; F1 micro = Accuracy; Cover–Hart.
- Ví dụ số: 0,971; 0,48; 4,46; 0,955; p = 0,0078.
- Toàn bộ Bảng 3.6, 3.7, 3.13, đối chiếu với cv_raw và classification_report; lời bình fold (3/2 fold, 0,00382) và các cặp nhầm (test_predictions).
- Mức sàn 4,55%/0,00395/8,26%/0,00803.
- Learning curve A: 1,65/0,79/0,29; 16 mẫu/lớp.
- Các khoảng đặc trưng của apple/grapes/chickpea/kidneybeans/rice/jute, ngưỡng ≥31,0.
- Nút DT: độ ẩm 79,50, 4 mẫu jackfruit 79,63–80,23, N 49–65, độ sâu 8.
- Các dẫn chiếu [3]–[6], [13]–[16], [18]; số mục, công thức và các hình/bảng còn lại.
