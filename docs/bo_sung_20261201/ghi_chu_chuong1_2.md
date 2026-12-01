# Ghi chú nguồn – bổ sung Chương 1–2 (viet1)

Tệp sinh: `make_ops.py` → `ops.json` (23 thao tác). Trang giáo trình = trang PDF (số in trùng số PDF). Kiểm neo bằng python trên bao_cao.txt sau khi gộp khoảng trắng và bỏ dòng đánh dấu trang.

## Thứ tự áp dụng
- `move_fig` Hình 3.13 có `after_anchor` nằm trong đoạn MỚI của P9 → phải áp SAU `insert_after` P9 (đã xếp đúng thứ tự trong ops.json).
- `replace` 2.5.2 (đoạn McNemar) chỉ thay phần sau câu đầu, nên câu "Để so sánh hai mô hình trên cùng tập test, nhóm dùng kiểm định McNemar." vẫn còn làm neo cho P9.
- Hai chuỗi xuất hiện 2 lần vì có trong DANH MỤC bảng/hình: "Không gian khảo sát và thiết lập chọn cấu hình KNN" (op 7) và "Hình 3.13:" (move_fig). Lần thứ hai là dòng danh mục → áp vào tên bảng/hình ở thân bài, danh mục cập nhật khi đánh lại trường.

## Nguồn từng đoạn
| Mục | Nội dung | Nguồn |
|---|---|---|
| P3 đoạn 1 | Bài toán phân loại có giám sát; Kaggle 2.200 bản ghi, 22 cây, 7 chỉ số | [11]; mô tả A ở 2.2.1 |
| P3 đoạn 2 | Prity: 9 mô hình, có KNN/DT/RF, 80/20, RF cao nhất; Mancer: 80/20, tìm kiếm lưới, Accuracy trước/sau | [9], [17] (chỉ lặp ý đã có ở 2.1 và đoạn trước Bảng 3.8, không lặp số) |
| P3 đoạn 3 | Cover–Hart: sai số 1-NN tiệm cận ≤ 2 lần sai số Bayes | [13] (kết quả chính của bài 1967) |
| P3 đoạn 4 | Định vị đề tài (chỉ nêu việc đề tài làm, không chê nghiên cứu trước) | nội dung báo cáo Ch.2–3 |
| P1 NB | Bayes, độc lập có điều kiện, bỏ P(x), dạng log, P(c) bằng tần suất (MLE), ưu điểm | GT tr.103–107 (6.2, 6.9–6.11), tr.106 MLE, tr.107/115 ưu điểm |
| P1 NB | Mật độ Gaussian theo lớp, var_smoothing = ε × phương sai lớn nhất | [14] (giáo trình không có công thức Gaussian) |
| P1 DT | Nút gốc/trong/lá, luật if–then | GT tr.129–131 |
| P1 DT | Entropy (8.1), IG, Gini (8.3); ví dụ 6/4 → 0,971 và 0,48 | GT tr.132–135. log₂22 ≈ 4,459; 1 − 1/22 ≈ 0,955 (tự tính) |
| P1 DT | ID3, CART nhị phân theo Gini, điều kiện dừng, quá khớp | GT tr.136–138 |
| P1 DT | sklearn dùng bản tối ưu của CART; max_depth, min_samples_leaf; cây kém ổn định | [15] Decision Trees |
| P1 RF | Bootstrap, chọn ngẫu nhiên đặc trưng, bỏ phiếu đa số, hội tụ, cận sai số theo độ mạnh/tương quan, OOB ≈ 1/3 | [16] Breiman 2001 |
| P1 RF | max_features mặc định "sqrt" (int(√7) = 2); sklearn lấy trung bình xác suất thay vì bỏ phiếu | [15] Forest; notebook dùng RandomForestClassifier(n_estimators=200, random_state=SEED), scikit-learn 1.7.2 (config.json) |
| P2 | Ma trận nhầm lẫn, precision/recall/F1, macro/weighted/micro, Accuracy | [4] mục 3.4 Metrics. F1 micro = Accuracy với bài toán đơn nhãn đa lớp (hệ quả định nghĩa) |
| P2 | hold-out, kiểm định chéo, phân tầng, theo nhóm, StratifiedGroupKFold, tìm kiếm lưới | [4] mục 3.1–3.2 |
| P2 | Thiên lệch lạc quan, kiểm định chéo lồng nhau | [4] (ví dụ "Nested versus non-nested cross-validation") |
| P2 | McNemar: b, c, χ² (b−c)²/(b+c); dạng chính xác nhị thức | [MC] McNemar 1947. Ví dụ b=8, c=0 → p = 2·0,5⁸ = 0,0078 khớp 3.4.6; kiểm thêm 9/2 → 0,0654 khớp "p ≈ 0,065" |
| P2 | η² = SS giữa lớp / SS toàn phần | **Không có TLTK trong 18 mục** – định nghĩa ANOVA chuẩn; đoạn hiện có ở 2.5.2 cũng không trích nguồn |
| P4 | Ưu/nhược KNN, khi nào dùng | GT tr.98–99 (5.4.1–5.4.3) |
| P4 | Vét cạn O(n·d) mỗi truy vấn; KD/Ball-Tree | [12] Nearest Neighbors (brute query O[DN]); 1.760 mẫu train A (Bảng 3.1) × 7 ≈ 12.320 |
| 2.4 | Rút gọn, dẫn về {S:mohinh}, {E:gauss}, {E:gini} | [14], [15], [16] |
| 2.5.2 | Câu dẫn về {E:acc}, {E:f1c}, {E:f1macro}, {E:mcnemar}, {E:eta}; xóa (2.5)–(2.7) | – |
| P9 | Mục tiêu, đầu vào/đầu ra, 5 khối | demo_core.py (validate_sample, load_run kiểm schema_version/features, recommend: predict_proba + top-3 + cảnh báo ngoài khoảng train và đồng điểm, neighbors: transform qua scale/select rồi kneighbors), app.py; Bảng 3.19 |
| Bảng 2.4 | Tên bảng, hai dòng nhóm, câu dẫn | phương án 1 trong de_xuat (người dùng đã duyệt) |
| 1.6, 2.6 | Bổ sung 1–2 câu | – |

## Chỗ chưa chắc
1. η² không có nguồn trong TLTK (nếu cần, điều phối viên quyết định thêm nguồn hay giữ như hiện tại).
2. UnicodeMath: các công thức dùng `▒`, `〖〗`, `¦` (nhị thức); `F1_macro` sẽ hiện "macro" nghiêng, đổi thành `F1_"macro"` nếu muốn chữ đứng; chỉ số dưới nhiều ký tự viết `σ_cj`, `μ_cj` (Word hiểu "cj" là một chỉ số khi không có dấu cách). Cần xem lại khi build: `nblog`, `rf` (arg max có chỉ số dưới), `mcnemar` (cận trên `min⁡(b,c)`), `eta` (ū).
3. Ký hiệu P2 dùng b, c cho McNemar trong khi c là chỉ số lớp ở cùng mục; đã gọi rõ "b là số mẫu…, c là số mẫu…" trong đoạn McNemar. Nếu muốn tránh trùng, đổi thành n₁₀, n₀₁.
4. Mục P3 là h3 cuối 1.1 (thành 1.1.3); P1, P2 là h2 chèn sau 1.4.2 (thành 1.5, 1.6; mục "Quy trình học máy" và "Kết luận chương" lùi số).
