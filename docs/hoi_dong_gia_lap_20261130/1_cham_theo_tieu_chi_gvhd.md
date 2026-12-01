> Ghi chú (30/11/2026): bảng chấm này dựa trên **tiêu chí của GVHD** (tieuchicham.docx). Tiêu chí của hội đồng bảo vệ chưa biết; điểm chỉ mang tính tham khảo.

# Bảng chấm của Chủ tịch hội đồng – Nhóm 08 (KNN khuyến nghị cây trồng)

Ngày chấm: 30/11/2026. Tài liệu: `nhom08m.pdf` (61 trang PDF; "tr." = số trang in), `crop.ipynb`, `outputs/crop_{a,b}_02/`, `app.py`, `demo_core.py`, `README.md`, `requirements.txt`, lịch sử Git.
Đã đối chiếu: số liệu Bảng 3.5, 3.7, 3.15 khớp với `comparison.csv`, `cv_summary.csv`, `knn_ablation.csv` của cả A và B. Notebook có 139 ô mã, không ô nào lỗi, số thứ tự thực thi liên tục (140→278). KHÔNG chạy lại notebook.
Thang: mỗi tiêu chí 0–1,0 (bước 0,25). [N] = điểm sản phẩm nhóm; [CN] = chấm khi bảo vệ.

## Bài kiểm tra 1 – Bài toán, khảo sát, tiền xử lý

| # | Tiêu chí | Điểm | Lý do | Minh chứng | Để đạt tối đa |
|---|---|---|---|---|---|
| 1 | [N] Phát biểu bài toán | 1,0 | Phân loại đa lớp có giám sát; đầu vào 7 đặc trưng (CT 2.2), đầu ra tên cây, 22/19 lớp, viết theo dữ liệu của nhóm | Mục 2.1, tr.14 | (Nên nói rõ một "bản ghi" tương ứng với thực thể nào; nguồn không ghi rõ) |
| 2 | [N] Mục tiêu và tiêu chí thành công | 0,75 | Có Bảng 2.1 mục tiêu–chỉ số; mức tham chiếu chỉ là "đạt hoặc vượt Gaussian NB", không có ngưỡng số và không gắn với nhu cầu thực tế | Bảng 2.1, tr.15; tr.14 | Nêu ngưỡng định lượng (ví dụ F1 macro ≥ 0,95, không lớp nào có recall < 0,8) và lý do chọn |
| 3 | [N] Nguồn và mô tả dữ liệu | 1,0 | Nguồn GitHub kèm SHA-256, giấy phép MIT/Apache 2.0, số mẫu, số đặc trưng, kiểu, từ điển dữ liệu; nêu rõ phần còn thiếu (đơn vị N/P/K) | Mục 2.2.1–2.2.2, Bảng 2.2–2.3, tr.15–16 | — |
| 4 | [N] Thống kê và phân bố | 1,0 | Bảng 3.2, histogram (A), phân bố nhãn (B), nhận xét cụ thể (đỉnh, đuôi lệch, trung bình/trung vị) | Bảng 3.2, Hình 3.1–3.3, tr.23–25 | (Nên thêm hình của B thay vì chỉ mô tả bằng lời) |
| 5 | [N] Quan hệ đặc trưng–nhãn | 1,0 | Pearson (P–K 0,736/0,803), boxplot K theo nhãn, MI; ≥3 nhận xét dẫn đến quyết định mô hình (giữ ngoại lai K, thử chuẩn hóa, chọn đặc trưng) | Hình 3.4–3.5, Bảng 3.14, tr.25–26, 37 | — |
| 6 | [N] Phát hiện vấn đề chất lượng | 1,0 | Định lượng thiếu, không hợp lệ, trùng (103), IQR từng cột, mất cân bằng (24–139), chồng lặp giữa hai nguồn (88%, 498 nhóm nhiều nhãn), nguy cơ rò rỉ | Bảng 3.3–3.4, tr.26–27; mục 2.2.3 | — |
| 7 | [N] Xử lý vấn đề chất lượng | 0,75 | Mỗi quyết định có lý do (giữ ngoại lai, giữ phân bố lớp, loại trùng); so sánh trước–sau chỉ ở dạng số đếm. Có `chuan_hoa_truoc_sau.csv` nhưng báo cáo không trình bày | Bảng 3.3, tr.26 | Thêm bảng/hình trước–sau (ví dụ phân bố nhãn B trước/sau loại trùng, thống kê trước/sau chuẩn hóa) |
| 8 | [N] Chuẩn bị dữ liệu | 1,0 | Chia nhóm + phân tầng, seed 42; scaler và SelectKBest nằm trong Pipeline nên fit theo từng fold; có kiểm tra tự động không có nhóm chung | Mục 2.2.4, Bảng 3.1, tr.16–17, 22; `crop.ipynb` (Pipeline, StratifiedGroupKFold, 16 assert) | — |
| 9 | [CN] Lý giải phương pháp/chỉ số | Chấm khi bảo vệ | Báo cáo đã chuẩn bị đủ: vì sao chọn F1 macro, 5 fold, cách chia theo nhóm, McNemar | Mục 2.5.2, tr.21 | Cả hai SV phải tự giải thích được |
| 10 | [CN] Vấn đáp/thực hành dữ liệu | Chấm khi bảo vệ | README mục 17 có bài luyện thực hành | README | — |

**Phần [N]: 7,5/8.**

## Bài kiểm tra 2 – Xây dựng, huấn luyện, đánh giá

| # | Tiêu chí | Điểm | Lý do | Minh chứng | Để đạt tối đa |
|---|---|---|---|---|---|
| 1 | [N] Lựa chọn thuật toán | 1,0 | 4 thuật toán phù hợp phân loại; có lý do (đầu vào số, dữ liệu nhỏ, giải thích được qua láng giềng; cây khác cơ chế) | Mục 2.3.1, 2.4, tr.17–19 | — |
| 2 | [N] Mô hình cơ sở | 0,75 | Gaussian NB làm baseline, có kết quả đầy đủ. Nhưng đây lại là mô hình mạnh nhất, không đóng vai trò "mức sàn"; không có dự đoán lớp đa số (DummyClassifier không có trong notebook) | Bảng 2.5, 3.5, 3.7 | Thêm DummyClassifier (most_frequent/stratified) làm mức sàn, giữ GNB làm baseline đơn giản |
| 3 | [N] Quy trình huấn luyện | 1,0 | Pipeline + GridSearchCV, fold dùng chung, random_state cố định, không rò rỉ | Mục 2.5.1, Hình 2.2; `crop.ipynb` | — |
| 4 | [N] Cài đặt bằng Python | 0,75 | Notebook chạy hết không lỗi, đường dẫn tương đối, dùng đúng thư viện; nhưng 1.018 dòng mã chỉ có 1 dòng chú thích `#` (65 ô markdown bù lại một phần) | `crop.ipynb` | Thêm chú thích ở các hàm và ô chính |
| 5 | [N] Huấn luyện–kiểm thử đúng | 1,0 | 5 fold trên tập train, báo cáo trung bình ± SD, test chỉ dùng sau khi chốt | Bảng 3.5, tr.27–28 | — |
| 6 | [N] Chỉ số phù hợp | 1,0 | Accuracy + F1 macro (dữ liệu B mất cân bằng), bảng so sánh với baseline, ma trận nhầm lẫn, lỗi theo lớp | Bảng 3.7, 3.10, Hình 3.6–3.7 | — |
| 7 | [N] Phân tích kết quả dự đoán | 1,0 | Cặp nhầm rice–jute, lỗi theo lớp của 4 mô hình, so sánh train–CV, chỉ ra quá khớp của Decision Tree, phân tích một bản ghi cụ thể | Mục 3.3.3, Bảng 3.9–3.10, tr.30–33 | — |
| 8–10 | [CN] | Chấm khi bảo vệ | Báo cáo đủ nền: CT 2.4, trọng số, Gini, giải thích vì sao GNB thắng (mục 3.4.6) | tr.18–19, 41–42 | — |

**Phần [N]: 6,5/7.**

## Bài kiểm tra 3 – Tối ưu, cải tiến, so sánh

| # | Tiêu chí | Điểm | Lý do | Minh chứng | Để đạt tối đa |
|---|---|---|---|---|---|
| 1 | [N] Phân tích hạn chế | 1,0 | Dựa trên bằng chứng: chênh Accuracy–F1, SD fold, learning curve, lỗi tập trung ở rice–jute | Mục 3.4.1, tr.33–34 | — |
| 2 | [N] Đề xuất giải pháp | 1,0 | Bảng 4 cặp hạn chế–bằng chứng–giải pháp–cơ sở lý thuyết | Bảng 3.12, tr.35 | — |
| 3 | [N] Cải tiến dữ liệu/đặc trưng | 1,0 | Chọn đặc trưng bằng MI trong Pipeline, đo tác động (−0,58/−0,22 điểm % với cấu hình tối ưu); kết quả âm nhưng giải thích được | Mục 3.4.3–3.4.4, Bảng 3.14–3.16 | — |
| 4 | [N] Thuật toán/cấu hình khác | 1,0 | Random Forest (Bagging), 162 cấu hình KNN, so sánh brute/KD-Tree/Ball-Tree | Bảng 2.4–2.5, 3.18 | — |
| 5 | [N] Tối ưu siêu tham số | 1,0 | GridSearchCV trên 5 fold, không dùng test để chọn; có bảng siêu tham số tối ưu | Bảng 2.4, 3.6, 3.13; Hình 3.8 | — |
| 6 | [N] So sánh trước–sau (ablation) | 1,0 | 4 biến thể, cùng fold, cùng chỉ số; tự nhận mức tăng có phần lạc quan, cần nested CV | Bảng 3.15–3.16, tr.37–39 | — |
| 7 | [N] Khả năng tổng quát hóa | 0,75 | Có so CV–test, SD, McNemar. Trừ vì: tập test đã được xem ở các lần chạy trước (tự khai, tr.29, 46, 47), chỉ một seed, chưa có nested CV | Mục 3.4.6, tr.40–42 | Lặp CV nhiều seed (RepeatedStratifiedKFold) hoặc nested CV, báo cáo khoảng tin cậy |
| 8 | [N] Trực quan hóa | 1,0 | Hình 3.8–3.10 có thanh lỗi, mỗi hình có nhận xét; nêu rõ trục tung bắt đầu từ 0,90 | tr.36, 40, 41 | (Thêm hình learning curve A) |
| 9–10 | [CN] | Chấm khi bảo vệ | Báo cáo đã có phân tích đánh đổi 4 yếu tố khi chọn mô hình cuối | tr.42 | — |

**Phần [N]: 7,75/8.**

## Bài thi kết thúc

| # | Tiêu chí | Điểm | Lý do | Minh chứng | Để đạt tối đa |
|---|---|---|---|---|---|
| 1 | [N] Mức hoàn thiện | 1,0 (tạm) | Đủ các bước từ dữ liệu đến demo Streamlit; chưa có tài liệu đối chiếu nhận xét của 3 mốc trước | Toàn báo cáo; `app.py` | Chuẩn bị 1 trang "đã sửa theo nhận xét mốc 1–3" |
| 2 | [N] Quy trình đúng và đầy đủ | 1,0 | Đủ chuỗi bài toán → cải tiến; không rò rỉ; đánh giá đúng phương pháp | Hình 2.2; Ch.2–3 | — |
| 3 | [N] Mã nguồn, chạy lại | 0,75 | Có README chi tiết, requirements ghim phiên bản, seed, outputs và joblib đã lưu trên Git. Trừ vì: McNemar (p≈0,008; 0,065), η² và excess kurtosis trong báo cáo KHÔNG có trong notebook hay script nào của repo nên giảng viên không chạy lại ra được; repo còn tệp cũ/thừa (`Crop recommendation final.ipynb`, `crop recommendation model`, template LaTeX, `promptbangiao.md`, `docs/meta-prompt/`) | `crop.ipynb` (grep không thấy mcnemar/kurtosis); `git ls-files` | Thêm ô tính McNemar/η²/kurtosis vào notebook (đọc `test_predictions.csv`); dọn tệp thừa |
| 4 | [N] Chất lượng mô hình | 1,0 | KNN không vượt baseline nhưng báo cáo trung thực, có kiểm định và giải thích 3 nguyên nhân, đúng điều khoản "hoặc giải thích rõ lý do" | Mục 3.4.6, tr.41–42 | — |
| 5 | [N] Chất lượng báo cáo | 0,75 | Bố cục đầy đủ, văn phong khoa học, hình/bảng đánh số, 18 TLTK, có khai báo AI. Trừ vì: Lời cảm ơn chỉ ghi tên Nông Hữu Thịnh, thiếu Nguyễn Quang Minh; ngày để trống "……"; bảng phân công không có cột ký; nhiều TLTK là tài liệu hướng dẫn sử dụng scikit-learn | tr.i, iv–v, 48–49 | Bổ sung tên Minh và ngày ở Lời cảm ơn; ký bảng phân công; thêm 1–2 giáo trình/bài báo gốc về KNN/đánh giá mô hình |
| 6–9 | [CN] | Chấm khi bảo vệ | Báo cáo + README (mục 15–17) đã chuẩn bị câu hỏi vấn đáp và thực hành | README | — |
| 10 | [CN] Thực hành + đóng góp | Chấm khi bảo vệ – **RỦI RO** | 13/13 commit đều của tài khoản Minhmuc (23/10–30/11, khoảng 5,5 tuần, không phủ 9 tuần); commit message không mô tả ("púh", danh sách tệp). Nông Hữu Thịnh không có commit nào; bảng phân công không có ngày | `git log` | Thịnh cần nhật ký công việc có ngày cho từng mốc; nếu không có thì theo mục V.4 tất cả [N] của Thịnh tối đa 0,5 và tiêu chí 10 tối đa 0,25 |

**Phần [N]: 4,5/5.**

## Tổng hợp dự kiến

| Bài | Điểm [N] | [CN] dự kiến nếu vấn đáp tốt (0,75–1,0/tiêu chí) | Tổng dự kiến |
|---|---|---|---|
| KT1 | 7,5/8 | 1,5–2,0 | 9,0–9,5 |
| KT2 | 6,5/7 | 2,25–3,0 | 8,75–9,5 |
| KT3 | 7,75/8 | 1,5–2,0 | 9,25–9,75 |
| Thi cuối | 4,5/5 | 3,75–5,0 | 8,25–9,5 |

Xếp loại dự kiến: **Giỏi đến Xuất sắc (khoảng 8,5–9,5)** cho sinh viên có minh chứng đóng góp.
Kịch bản rủi ro cho Nông Hữu Thịnh nếu không bổ sung nhật ký có ngày: [N] mỗi bài bị chặn ở 0,5/tiêu chí → KT1 ≤ 4,0 + CN, KT2 ≤ 3,5 + CN, KT3 ≤ 4,0 + CN, thi cuối ≤ 2,5 + CN (tiêu chí 10 ≤ 0,25) → khoảng 5–6 điểm.

## 3 điểm mạnh
1. Thiết kế đánh giá chặt: chia theo nhóm + phân tầng, Pipeline fit theo fold, fold dùng chung, ablation 4 biến thể, McNemar. Số liệu trong báo cáo khớp với outputs đã lưu.
2. Trung thực khoa học hiếm thấy: tự nhận KNN thua baseline (p≈0,008), B trùng 88% với A, test đã từng được xem, mức tăng tối ưu có phần lạc quan.
3. Sản phẩm trọn vẹn: gói joblib có kiểm tra nạp lại, demo Streamlit hiển thị láng giềng và cảnh báo ngoài miền, README hướng dẫn bảo vệ rất đầy đủ.

## 3 rủi ro bị trừ điểm lớn nhất
1. **Minh chứng đóng góp**: Git chỉ có một tác giả (Minhmuc), không phủ 9 tuần, commit message kém → có thể chặn toàn bộ [N] của Thịnh ở 0,5 (mục V.4) và tiêu chí 10 thi cuối ở 0,25.
2. **Khả năng chạy lại không trọn**: McNemar, η², kurtosis không có trong mã nguồn; giảng viên chạy lại sẽ không ra các số này (tiêu chí cuối 3, có thể kéo theo 4).
3. **Tổng quát hóa và hình thức**: test đã xem trong quá trình phát triển, chỉ một seed; Lời cảm ơn thiếu tên Minh, ngày trống; baseline thiếu mức sàn lớp đa số.
