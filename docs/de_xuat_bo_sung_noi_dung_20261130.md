# Đề xuất bổ sung nội dung báo cáo nhóm 08 (30/11/2026)

Vai: giảng viên hướng dẫn. Chỉ đọc; mọi số liệu dưới đây lấy từ tệp đã có trong `outputs/crop_a_02`, `outputs/crop_b_02` hoặc giáo trình/TLTK đã trích. Không cần chạy lại notebook hay fit mô hình. Chỉ có bước **vẽ lại hình từ CSV đã lưu** (matplotlib) ở mục (a) và P6 (nếu muốn).

## 0. Chẩn đoán: báo cáo mỏng ở đâu

| Phần | Nhóm 08 (trang in) | main (3) | Báo cáo DL | Nhận xét |
|---|---|---|---|---|
| Ch.1 Cơ sở lý thuyết | 13 tr. (1–13) | ~8 tr. nhưng có mục "Các mô hình học máy sử dụng", "Tối ưu hóa mô hình", "Đánh giá mô hình" | 19 tr. (có nền toán: xác suất, entropy, gradient) | **Thiếu hẳn lý thuyết của chính 3 mô hình so sánh và lý thuyết đánh giá phân loại** (ma trận nhầm lẫn, precision/recall, k-fold, tìm kiếm lưới). Không có mục tổng quan nghiên cứu liên quan. |
| Ch.2 Phương pháp | 8 tr. (14–21) | 13 tr. | 20 tr. (mỗi mô hình 1–3 trang, có hình kiến trúc) | Gaussian NB, Decision Tree, Random Forest mỗi mô hình chỉ 1 đoạn (tr.19). McNemar và η² chỉ mô tả bằng lời, không có công thức. Không có thiết kế chương trình minh họa (mẫu H02 yêu cầu "kiến trúc"). |
| Ch.3 Thực nghiệm | 25 tr. | ~28 tr. | 17 tr. | Khá đủ, nhưng thiếu: kết quả theo lớp (precision/recall), độ nhạy lưới DT/RF, điểm từng fold, mức sàn lớp đa số, mục thảo luận, mục hạn chế riêng. |

## 1. Danh sách bổ sung xếp ưu tiên (tổng ~13 trang lõi + ~2 trang tùy chọn)

### P1. Ch.1 – mục mới "1.5 Các mô hình phân loại sử dụng" (đặt trước "Quy trình học máy", đánh số lại) — ~3 trang
- **Nội dung**:
  - *Naive Bayes*: định lý Bayes P(c|x) ∝ P(c)·∏P(xⱼ|c); giả định độc lập có điều kiện; mật độ Gaussian P(xⱼ|c) = (1/√(2πσ²_cj))·exp(−(xⱼ−μ_cj)²/(2σ²_cj)); quy tắc quyết định dạng log (tổng log để tránh tràn số); vai trò var_smoothing (cộng một phần nhỏ phương sai lớn nhất vào σ²). Ưu/nhược theo giáo trình.
  - *Cây quyết định*: cấu trúc nút/nhánh/lá; độ vẩn đục: Entropy H = −Σp_c·log₂p_c, Information Gain, Gini = 1 − Σp_c²; thuật toán tham lam (ID3/C4.5/CART), CART chia nhị phân theo ngưỡng của biến số; tiêu chí dừng (max_depth, min_samples_leaf) và liên hệ với quá khớp ở 1.4.2. Có thể dùng **một ví dụ tính Entropy/IG nhỏ** theo giáo trình tr.139–142.
  - *Rừng ngẫu nhiên*: bagging (lấy mẫu bootstrap), chọn ngẫu nhiên tập con đặc trưng tại mỗi nút (mặc định √d với phân loại), bỏ phiếu đa số; lý do giảm phương sai (các cây ít tương quan) theo Breiman; khái niệm lỗi ngoài túi (OOB) chỉ nêu định nghĩa.
- **Hệ quả cho Ch.2**: mục 2.4 rút về "cấu hình cụ thể + lý do dùng làm đối chiếu", tham chiếu ngược về 1.5 để không trùng.
- **Nguồn**: Giáo trình tr.102–115 (Naive Bayes), tr.129–149 (Cây quyết định, Entropy/IG/Gini); TLTK [14] Naive Bayes, [15] Decision Trees/Forest, [16] Breiman.
- **Lý do được đánh giá cao**: mẫu H02 yêu cầu "nền tảng khoa học"; hiện ba mô hình đối chiếu xuất hiện trong kết quả mà không có cơ sở lý thuyết. Báo cáo main (3) và DL đều có mục này. Cũng chuẩn bị cho câu hỏi vấn đáp "vì sao Gaussian NB thắng".

### P2. Ch.1 – mục mới "1.6 Đánh giá mô hình phân loại" — ~2,5 trang
- **Nội dung**:
  - Ma trận nhầm lẫn đa lớp (hàng = nhãn thật, cột = nhãn dự đoán), TP/FP/FN theo lớp c.
  - Precision_c, Recall_c, F1_c; ba kiểu lấy trung bình macro/weighted/micro, khi nào dùng macro (lớp lệch). Đưa công thức (2.5)–(2.7) lên đây, Ch.2 chỉ tham chiếu.
  - Hold-out, k-fold, k-fold phân tầng, chia theo nhóm (lý do tồn tại StratifiedGroupKFold); tìm kiếm lưới kết hợp kiểm định chéo; thiên lệch lạc quan khi chọn cấu hình tốt nhất trên cùng fold (liên hệ ý đã viết ở 3.4.6) và kiểm định chéo lồng nhau (chỉ nêu khái niệm, đã có trong hướng phát triển).
  - **Công thức** kiểm định McNemar (bảng 2×2 b, c; dạng chính xác: p = 2·Σ_{i≤min(b,c)} C(b+c,i)·0,5^{b+c}) và η² = SS_giữa lớp / SS_toàn phần. Hiện Ch.2 (tr.21) chỉ tả bằng lời.
- **Nguồn**: TLTK [4] mục 3 Model selection and evaluation; giáo trình tr.145 (precision/recall), tr.30–36 (thiên lệch–phương sai, quy trình dự án). McNemar dùng tài liệu chuẩn — cần bổ sung 1 TLTK (ví dụ Dietterich 1998, Neural Computation 10(7):1895–1923) **sau khi người dùng xác minh**.
- **Lý do**: báo cáo dùng F1 macro, ma trận nhầm lẫn, McNemar xuyên suốt Ch.3 nhưng không định nghĩa đầy đủ; người chấm tiêu chí "phương pháp đánh giá" sẽ tìm mục này.

### P3. Ch.1 – mục "1.1.3 Học máy trong khuyến nghị cây trồng và các nghiên cứu liên quan" — ~1–1,5 trang
- **Nội dung**: bài toán khuyến nghị cây trồng là phân loại có giám sát; tóm tắt Prity và cs. [9] (9 mô hình, 2.200 mẫu, RF cao nhất 99,31%), Mancer và cs. [17] (so trước/sau tìm kiếm lưới), nguồn dữ liệu Kaggle [11]; nền tảng KNN của Cover–Hart [13]; khoảng trống mà đề tài nhắm tới: các nghiên cứu thường chỉ báo accuracy một lần chia, ít phân tích lỗi theo lớp, ít kiểm soát rò rỉ/trùng lặp giữa nguồn → đề tài đóng góp gì. Một bảng nhỏ "Nghiên cứu – dữ liệu – mô hình – chỉ số – hạn chế".
- **Nguồn**: [9], [11], [13], [17] (đã có trong TLTK). Không thêm số mới ngoài Bảng 3.8; Bảng 3.8 giữ ở Ch.3 để so sánh.
- **Lý do**: mẫu H02 yêu cầu "bối cảnh, phát biểu bài toán"; hiện Ch.1 hoàn toàn là lý thuyết chung, không có đoạn nào đặt đề tài vào bối cảnh nghiên cứu.

### P4. Ch.2 – làm dày mục 2.3 KNN — ~1 trang
- **Nội dung**: (i) ưu điểm/hạn chế KNN theo giáo trình tr.98–99 (không cần huấn luyện, nhạy thang đo, chi phí dự đoán, lời nguyền số chiều – nối Hình 1.6); (ii) độ phức tạp: fit O(1)/lưu dữ liệu, truy vấn vét cạn O(n·d) mỗi mẫu; (iii) nguyên lý KD-Tree (chia không gian theo trục, cắt tỉa nhánh) và Ball-Tree (siêu cầu lồng nhau), khi nào lợi (d nhỏ, n lớn) — làm nền cho Bảng 3.18; (iv) xử lý hòa phiếu và trường hợp khoảng cách bằng 0 với trọng số distance (đây chính là lý do điểm train A = 1).
- **Nguồn**: giáo trình tr.87–100 (có Minkowski tr.89, KD tr.99); [12].
- **Lý do**: KNN là đối tượng chính nhưng phần lý thuyết hiện ~2 trang; bổ sung phần (iv) giúp giải thích sẵn kết quả train = 1 ở Ch.3 và learning curve A.

### P5. Ch.3 – mục "Kết quả theo lớp" (đặt cuối 3.3.2 hoặc đầu 3.3.3) — ~1,5 trang
- **Nội dung**: Bảng precision/recall/F1 theo lớp trên tập test **chỉ cho các lớp có F1 < 1 ở ít nhất một mô hình** (A: rice, jute, pigeonpeas, lentil, maize, mothbeans, blackgram; B: jackfruit, arecanut, cotton, maize) × 4 mô hình. Lời bình phân biệt precision và recall, ví dụ: KNN A lớp jute precision 0,826 nhưng recall 0,95 → jute "hút" mẫu rice; rice precision 0,941, recall 0,80. Decision Tree B: jackfruit precision 1,0 recall 0,20, arecanut precision 0,556 recall 1,0 → lỗi một chiều jackfruit→arecanut. Gaussian NB A: rice recall 0,90, jute precision 0,909 – cùng cặp khó.
- **Nguồn**: `*_classification_report.csv` (KNN, GaussianNB, DecisionTree, RandomForest) của A và B.
- **Lý do**: Bảng 3.10 chỉ đếm số mẫu sai (phía recall); phía precision chưa được trình bày. Người chấm tiêu chí "phân tích lỗi" đánh giá cao khi tách được hai loại sai.

### P6. Ch.3 – "Độ nhạy siêu tham số của các mô hình đối chiếu và độ ổn định theo fold" (cuối 3.3.1) — ~1,5 trang
- **Nội dung**:
  - Bảng toàn bộ lưới DT (6 cấu hình) và RF (4 cấu hình) trên A và B: F1 macro CV ± SD, F1 train. Số đã có: DT A — None/1: 0,9875; None/3: 0,9784; 5/1 = 5/3: 0,3122; 10/1: 0,9785; 10/3: 0,9734. DT B — 0,9842 / 0,9722 / 0,6059 / 0,9842 / 0,9722. RF A 0,9942–0,9943, RF B 0,9967–0,9982 (gần như không nhạy). GNB: ba giá trị var_smoothing cùng 0,9937 (A) và 0,9994 (B).
  - Lời bình: độ sâu 5 dưới khớp vì 22 lớp cần ít nhất ⌈log₂22⌉ = 5 tầng ngay cả khi mỗi phép chia tách lớp hoàn hảo, trong khi chia tham lam không đạt điều đó; min_samples_leaf = 3 giảm ~1 điểm phần trăm; RF ít nhạy với lưới vì bỏ phiếu trung bình hóa. Kết luận: lưới đối chứng nhỏ không làm thiệt các mô hình so sánh.
  - Bảng F1 macro **từng fold** của cấu hình được chọn (4 mô hình × 5 fold × 2 bộ). Ví dụ A: KNN 0,9832/0,9837/0,9858/0,9826/0,9830 (rất đều) so với DT 0,9886/0,9830/0,9915/0,9971/0,9772; B: DT fold 3 chỉ 0,9690. Cho thấy SD nhỏ của KNN A đến từ đâu.
- **Nguồn**: `DecisionTree_cv_raw.csv`, `RandomForest_cv_raw.csv`, `GaussianNB_cv_raw.csv`, `KNN_cv_raw.csv` (cột split0–4_test_f1_macro).
- **Lý do**: hiện báo cáo chỉ nêu 0,312/0,606 trong một câu; tiêu chí "tối ưu/so sánh công bằng" sẽ hỏi lưới đối chứng có đủ không. Bảng theo fold cũng trả lời phần "kiểm định ghép cặp chỉ mang tính mô tả" mà hội đồng giả lập đã nêu.

### P7. Ch.3 – thay Hình 3.5 bằng phân bố cả 7 đặc trưng theo cây — ~1,2 trang (tăng ~0,8 so với hiện tại)
- **Nội dung**: dùng `features_by_crop.png` (7 boxplot theo 22 nhãn, tập train A). Lời bình theo từng đặc trưng: K của apple/grapes ~200, P của apple/grapes > 120; độ ẩm của chickpea (~17) và kidneybeans (~22) thấp tách biệt; lượng mưa rice cao nhất (~180–300) nhưng chồng với jute/coconut (150–225) và độ ẩm rice–jute cùng ~80 → giải thích sẵn cặp nhầm rice–jute (đỡ phải giải thích dồn ở 3.4.1); nhiệt độ grapes/orange/papaya và pH mothbeans dải rất rộng. Nhận xét chung: phần lớn lớp có dải hẹp trên từng biến → lý giải vì sao Gaussian NB hiệu quả.
- **Nguồn**: `outputs/crop_a_02/features_by_crop.png` (đã có, không cần vẽ). Lưu ý tiêu đề trong hình là tiếng Việt lẫn tên cột tiếng Anh — chấp nhận được, hoặc vẽ lại nếu muốn đồng bộ.
- **Lý do**: không trùng với các hình vừa cắt (đó là phân bố nhãn, lượng mưa B, MI); hình này là bằng chứng trực tiếp cho thảo luận mô hình. Báo cáo main (3) có mục "Quan hệ giữa các biến và với nhãn" dày hơn.

### P8. Ch.3 – mục mới "3.4.7 Thảo luận" (hoặc 3.6 trước Kết luận chương) — ~1,5 trang
- **Nội dung**:
  1. **Mức sàn lớp đa số** (hội đồng giả lập đã chỉ ra còn thiếu): luôn đoán lớp nhiều nhất → A: rice 20/440, Accuracy 4,55%, F1 macro ≈ 0,0040; B: rice 28/339, Accuracy 8,26%, F1 macro ≈ 0,0080. Mọi mô hình vượt xa mức sàn, nên khác biệt cần đọc là giữa các mô hình mạnh.
  2. Vì sao Gaussian NB ≥ KNN trên A: lớp có dải hẹp gần đối xứng trên từng biến (P7), η² cao (đã có ở 3.4.6) → giả định Gaussian theo lớp gần đúng; KNN thang gốc + Manhattan bị lượng mưa và K (biên độ lớn) chi phối khoảng cách.
  3. Vì sao Decision Tree yếu nhất trên B: lớp ít mẫu (jackfruit 5 mẫu test) dễ bị một ngưỡng chia "nuốt"; RF khắc phục bằng bỏ phiếu.
  4. Đánh đổi độ chính xác – khả năng giải thích – chi phí: lý do vẫn chọn KNN cho demo (giải thích qua láng giềng, Hình 3.12) dù không cao nhất.
- **Nguồn**: `test_predictions.csv` (đếm nhãn, không cần mô hình), classification report, Bảng 3.14, 3.18; mục 3.4.6 đã có η² và McNemar.
- **Lý do**: main (3) có hai mục "Thảo luận"; báo cáo hiện đưa số liệu nhiều nhưng ít diễn giải tổng hợp — đây là chỗ người chấm phân biệt "báo cáo kết quả" và "hiểu kết quả".

### Tùy chọn (nếu cần đủ trang)
- **P9. Ch.2 – mục "2.6 Thiết kế chương trình minh họa"** (~1 tr.): chuyển Hình 3.13/`kien_truc_ung_dung.drawio` lên Ch.2, mô tả mô-đun (`demo_core.py`: kiểm tra đầu vào, tải gói, top-3, tìm láng giềng; `app.py`: giao diện Streamlit), đặc tả đầu vào/đầu ra và quy tắc hợp lệ (đã có ở 2.2.3). Ch.3 mục 3.5 chỉ còn kết quả chạy. Lý do: mẫu H02 Ch.2 có "kiến trúc hệ thống". Nguồn: `app.py`, `demo_core.py`, Bảng 3.19.
- **P10. Ch.3 – "Hạn chế của đề tài" thành mục riêng** (~0,7 tr. ròng): bảng Hạn chế – Ảnh hưởng đến kết luận – Hướng khắc phục (B trùng 88% với A; test đã xem; một seed; lớp 5 mẫu test; điểm top-3 chưa hiệu chỉnh…), Kết luận rút gọn tương ứng. Báo cáo DL có mục 3.5.4 tương tự. Nguồn: đoạn hạn chế ở KẾT LUẬN.
- **P11. Learning curve A** (xem (a)): +0,3 tr.

### Tổng ước lượng
P1 3 + P2 2,5 + P3 1,25 + P4 1 + P5 1,5 + P6 1,5 + P7 0,8 + P8 1,5 = **~13 trang**; thêm P9–P11 ≈ 2 trang nếu cần dư.

Lưu ý tránh trùng: P2 kéo công thức Accuracy/F1 từ 2.5.2 lên Ch.1 (Ch.2 chỉ tham chiếu); P1 làm 2.4 ngắn lại ~0,3 tr. — đã trừ trong ước lượng.

## 2. Trả lời (a): learning curve của A

**Vì sao hiện chỉ có hình B**: điểm train A bằng 1,00000 ở mọi mức (trọng số distance: mỗi mẫu train là láng giềng của chính nó ở khoảng cách 0), đường train là đường thẳng nên trước đây coi là "không có thông tin". Nhưng đường kiểm định của A vẫn có thông tin và hội đồng giả lập đã ghi "Thêm hình learning curve A".

**Đề xuất**: thay Hình 3.9 bằng **một hình 2 panel A | B** (cùng trục tung, ví dụ 0,78–1,01; trục hoành là số mẫu train mỗi fold; đường train và kiểm định có dải ±SD). Tên hình: "Learning curve của KNN tối ưu trên A và B". Ở panel A, ghi chú ngay trên hình: "train = 1 do trọng số distance". Không tạo hình riêng cho A (tốn chỗ, khó so). Vẽ bằng matplotlib từ `crop_a_02/knn_learning_curve.csv` và `crop_b_02/knn_learning_curve.csv`, lưu script vào `docs/scripts_bao_cao/`.

**Lời bình gợi ý cho A** (thay câu cuối hiện tại):
"Trên A, F1 macro trên tập train luôn bằng 1 do trọng số theo khoảng cách (mục 3.3.1), nên đường này không dùng để đánh giá quá khớp. Điểm kiểm định tăng từ 0,95633 (352 mẫu) lên 0,97284, 0,98075 và 0,98366 (1.408 mẫu); mức tăng sau mỗi bước giảm dần (1,65; 0,79; 0,29 điểm phần trăm) và độ lệch chuẩn giảm từ 0,01351 xuống 0,00111, cho thấy đường kiểm định gần bão hòa. Ngay ở 25% dữ liệu, A đã đạt 0,956, cao hơn nhiều B (0,858), vì A cân bằng: 352 mẫu vẫn cho khoảng 16 mẫu mỗi lớp, trong khi các lớp nhỏ của B gần như biến mất. Vì vậy, với A, thêm dữ liệu cùng phân bố khó cải thiện đáng kể; giới hạn còn lại nằm ở các cặp lớp chồng lấn như rice–jute (mục 3.4.1)."

## 3. Trả lời (b): Bảng 2.4

Nguyên nhân nghe lạ: (1) "Siêu tham số khảo sát" là cụm danh từ ghép kiểu dịch; (2) "Biến đổi thang đo" không phải siêu tham số của KNN mà là bước trong chuỗi xử lý, nên gọi cả nhóm là "siêu tham số" chưa chính xác.

| Phương án | Tên bảng | Dòng nhóm 1 | Dòng nhóm 2 | Cột |
|---|---|---|---|---|
| 1 (khuyên dùng) | Lưới cấu hình KNN và cách chọn cấu hình | Các giá trị được thử | Cách chọn cấu hình | Thành phần – Giá trị |
| 2 | Các cấu hình KNN được thử và thiết lập tìm kiếm lưới | Lưới tham số | Thiết lập tìm kiếm | Thành phần – Giá trị |
| 3 | Thiết lập tìm kiếm lưới cho KNN | Thành phần của chuỗi xử lý KNN | Đánh giá và chọn cấu hình | Thành phần – Giá trị thử |

Câu dẫn đi kèm phương án 1: "Bảng 2.4 liệt kê 162 cấu hình KNN được thử, gồm số láng giềng, khoảng cách, trọng số và cách biến đổi thang đo, cùng cách đánh giá để chọn cấu hình."
