# QA đợt 3 – nhom08m_3.pdf (giảng viên phản biện, chỉ đọc)

Số trang = số trang in. Câu sửa cụ thể nằm trong qa/sua.json (11 mục, old khớp đúng 1 lần trong ML_text_v6).

## Chặn in
1. Tr.31 (#42) "các điểm K cao ... được giữ lại vì chúng giúp phân biệt apple và grapes" – SAI: trung vị K của apple ≈200 và grapes ≈201 (tr.30), K không phân biệt hai lớp này với nhau. → "...vì chúng giúp tách apple và grapes khỏi các lớp còn lại."
2. Tr.47 (#64, sau khi xóa nửa câu) "...do lấy mẫu; Ngoài ra, cấu hình..." – chữ hoa sau dấu chấm phẩy. → "...do lấy mẫu. Ngoài ra, ..."

## Nên sửa
3. Tr.32 (#43) "và kết quả trên hai bộ phụ thuộc lẫn nhau" – mơ hồ, làm mờ giới hạn "B không phải bằng chứng độc lập". → "...; vì B gần như là tập con của A, kết quả trên B chủ yếu lặp lại bằng chứng từ A."
4. Tr.34 (#46) lặp "chủ yếu ... chủ yếu". → "điểm 1 trên tập train là hệ quả của trọng số theo khoảng cách, nên chênh lệch 0,01634 chủ yếu do cách tính điểm train".
5. Tr.35 (#47) "điểm test có thể lạc quan hơn trên dữ liệu mới" – sai ngữ pháp/nghĩa. → "điểm test có thể cao hơn hiệu quả thực trên dữ liệu chưa từng dùng."
6. Tr.7 (#20) "chỉ khắc phục được bằng cách mở rộng nguồn thu mẫu" – khẳng định tuyệt đối. → "Muốn khắc phục các giới hạn này cần mở rộng nguồn thu mẫu [1]."
7. Tr.45 (#58) "tăng 3,62 điểm" – thiếu "phần trăm", không thống nhất với #59 và tr.44 ("1,33 điểm phần trăm").
8. Tr.35 Bảng 3.8 + lời dẫn: trộn "80/20" và "80:20" → thống nhất "80/20" (lời dẫn có trong sua.json; 2 ô bảng dòng Mancer sửa tay).

## Tùy chọn
9. Tr.5 (#11) "trung vị phản ánh vị trí trung tâm tốt hơn" → "vị trí của phần lớn quan sát" (chính xác hơn).
10. Tr.8 (#22) "Số 0 chỉ được coi là thiếu khi quy ước của nguồn ghi rõ" – hẹp hơn thực tế → thêm "hoặc khi 0 không phải giá trị hợp lệ của biến".
11. Tr.19 (#35) "là hai lớp khác nhau" → "được xem là hai lớp khác nhau" (đây là quyết định dựa trên bằng chứng, không phải sự thật đã xác lập).
12. Tr.1 (#1) "Như vậy, học sâu là nhánh của học máy..." lặp ý hai câu ngay trước; có thể bỏ "Như vậy," hoặc gộp.
13. Tr.48–49: ý "RF hơn KNN, p ≈ 0,065, chưa có ý nghĩa ở mức 0,05" xuất hiện 2 lần cách nhau 1 đoạn; tr.48 "Random Forest cũng là mô hình cao nhất ở Prity [9] (Bảng 3.8)" lặp tr.35. Có thể rút một chỗ.
14. Tr.49 "tỷ lệ phương sai giữa các lớp (η²)" – nên trỏ về định nghĩa: "η² (mục 2.5.2)" để thống nhất cách gọi.

## Đã kiểm, đạt
- 71 câu: 67 câu/xóa đã áp đúng; câu gốc không còn trong v6; không câu nào tham chiếu tới câu đã xóa (kiểm ngữ cảnh #2, 3, 8, 14, 17, 19, 28, 31, 33, 34, 36, 49, 52, 55, 61, 64). Ngoài #42, #43, #47, #20 ở trên, các câu mới giữ đúng ý; giới hạn quan trọng vẫn còn ở Kết luận (tr.55: A/B không độc lập, thiếu địa điểm/thời gian, chưa lặp seed).
- #59 "0,58/0,22 điểm phần trăm" và #58 "3,62" khớp knn_ablation_effects.csv; #56 0,71/1,732 = 41% đúng; #71 RF test F1 0,99318 (A), 1,00000 (B) đúng; #46 chênh 0,00182 đúng.
- Bảng 3.5 cột mới khớp best_params (A: k=3 Manhattan distance passthrough; RF max_depth 10; B: k=5 Euclidean uniform MinMax; RF None; NB 1e-11; n_estimators=200 trong notebook).
- Bảng 3.8: số liệu bộ A khớp comparison.csv (97,73/99,55/97,95/99,32); Mancer khớp Bảng 4 và Bảng 6 của bài (trước: 97,72/99,31/98,18/99,09; sau: 98,41/99,31/98,41/99,54); câu "GNB và RF trên 99%, KNN và DT thấp hơn" đúng với mọi dòng; lời văn có rào "so sánh tương đối", không quá mức.
- McNemar (chỉ xét mẫu bất đồng, H0 hai loại ngang nhau, p chính xác theo nhị thức) và η² (tỷ lệ phương sai đặc trưng được giải thích bởi nhãn, 0–1) định nghĩa đúng.
- Hình 3.17 (tr.53) khớp mô tả 3.5.3: chọn bộ → nhập/tạo mẫu → kiểm tra miền giá trị + cảnh báo ngoài khoảng train → nạp gói đã lưu → tính điểm theo lớp, láng giềng → top-3, nhãn thật, cảnh báo.
- Đánh số: mọi tham chiếu Bảng 3.5–3.21, Hình 3.1–3.17 trỏ đúng; danh mục hình/bảng và mục lục khớp số trang; trích dẫn [1]–[18] xuất hiện theo thứ tự, [17] Mancer khớp TLTK, không còn "[M]".
- Quy ước: không còn "cải tiến", KNN_final/start_/tuned_, "tập huấn luyện/kiểm tra", "cross-validation" (chỉ trong ngoặc giải nghĩa nested), "CV" chỉ ở tiêu đề cột; ô trống Bảng 3.8 ghi "-"; Bảng 2.4 dòng nhóm gộp ô, hợp lệ.
