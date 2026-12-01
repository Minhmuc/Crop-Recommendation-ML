# Kết quả kiểm chứng đề xuất bổ sung (de_xuat_bo_sung_noi_dung_20261130.md)

Quy ước trang: "tr." = số trang in của nhom08m.pdf (= trang PDF − 10). Báo cáo khác ghi trang PDF (p.).
Nguồn đối chiếu trong máy: main (3).pdf (68 p., đề tài dự báo chuỗi thời gian), Baocao_Nhom01.pdf (76 p., nhận dạng chữ viết tay), baocaocodong_v4.pdf (DL, 71 p.), giáo trình (199 p.), 4 bài báo cùng bộ dữ liệu (ceur = Mancer [17], atlantis, farmer, agroxai).

## Bảng kết luận

| Mục | Nguồn thật làm tương tự | Nguồn nội dung | Trùng lặp với báo cáo | Kết luận |
|---|---|---|---|---|
| P1 Lý thuyết GNB/DT/RF ở Ch.1 | 3: main(3) mục 1.3 "Các mô hình học máy sử dụng" (1.3.2 cây quyết định, 1.3.3 rừng ngẫu nhiên, p.3 mục lục); Nhom01 1.3.4 "Các bộ phân loại" (p.7); DL Ch.1 nền toán (p.3) | Giáo trình: Naive Bayes ch.6 p.102–117 (log tr.107, Gaussian p.107/116); Cây quyết định ch.8 p.129–149 (Entropy/IG/Gini, ví dụ p.139–142). **Giáo trình không có chương RF** (chỉ nhắc p.36, 82, không có "bagging/bootstrap") → RF phải viết từ [15][16] | Có: 2.4 tr.19 đã có 1 đoạn/mô hình (Gini, Bagging 200 cây) | **Giữ** – có tiền lệ và nguồn; rút 2.4 tránh trùng; phần RF chỉ dựa [15][16] |
| P2 Lý thuyết đánh giá + công thức McNemar, η² | 3: main(3) 1.5 "Đánh giá mô hình" (chỉ số, kiểm định chéo, p.4); Nhom01 2.6 "Các độ đo" có ví dụ tính (p.8); DL 2.4.4 "Tiêu chí đánh giá" (p.4) | Giáo trình p.145 chỉ **liệt kê** confusion matrix/precision/recall trong đoạn mã, không có công thức; **không có k-fold** (chỉ nhắc "xác thực chéo" p.98,166,168) → dùng [4]. McNemar 1947 DOI đã xác minh (Crossref); Dietterich 1998 DOI đã xác minh | Có: công thức (2.5)–(2.7) và mô tả McNemar/η² bằng lời ở 2.5.2 tr.21 | **Giữ có điều kiện** – chuyển, không nhân đôi; thêm TLTK McNemar/Dietterich; bỏ dẫn "giáo trình tr.145" làm nguồn công thức |
| P3 Nghiên cứu liên quan Ch.1 | 3: Nhom01 1.6 "Tổng quan… công trình tiêu biểu, tổng hợp kết quả" (p.7, tr.22–27); bài Trần Bá Thuấn (ĐH Huế) mục "2. Tổng quan nghiên cứu"; ceur/atlantis có tổng quan trong Introduction. main(3) và DL **không** có mục này | [9],[11],[13],[17] đã trong TLTK | Có: Prity ở 2.1 tr.14; Bảng 3.8 + đoạn so sánh tr.29–30 | **Giữ có điều kiện** – ≤1 trang, không lặp số Bảng 3.8; câu "khoảng trống" (nghiên cứu chỉ báo accuracy một lần chia) phải kiểm lại từng bài, ceur có CV và tinh chỉnh lưới |
| P4 Ưu/nhược, độ phức tạp KNN | 1 (main(3) "Ưu điểm/Nhược điểm" p.36 cho mô hình của họ); DL/Nhom01 không | Giáo trình 5.4 ưu/hạn chế p.98–99, Minkowski p.89, KD p.99; [12] | Một phần: (iv) khoảng cách 0 → train = 1 đã có tr.29; KD/Ball-Tree đo ở 3.4.5 | **Giữ có điều kiện** – chỉ thêm (i)–(iii), bỏ (iv) hoặc tham chiếu tr.29 |
| P5 Precision/recall/F1 theo lớp | 3: Hue paper bảng precision/recall + ma trận nhầm lẫn (p.9, 11); DL 3.4.2 "Ma trận nhầm lẫn và loại sai" (p.4); ceur bảng precision/recall theo mô hình | `*_classification_report.csv` (đã kiểm) | Một phần: Bảng 3.10 (đếm sai), ma trận nhầm lẫn Hình 3.6–3.7 | **Giữ** – nhưng sửa danh sách lớp A (thiếu cotton, kidneybeans) |
| P6 Bảng lưới DT/RF/GNB + F1 từng fold | 2: ceur (Mancer) so sánh trước/sau tinh chỉnh, Table 3–4; main(3) 3.4 kết quả kiểm định chéo, 4.3 tối ưu siêu tham số (p.5) | `*_cv_raw.csv` (đã kiểm, khớp) | Một phần: 0,312/0,606 tr.28; Bảng 2.5 lưới | **Giữ có điều kiện** – số đúng; viết lại lập luận ⌈log₂22⌉ (độ sâu 5 cho tối đa 32 lá ≥ 22, nên chỉ là "vừa đủ về lý thuyết") |
| P7 Phân bố 7 đặc trưng theo cây | 2: main(3) 2.3.4 "Quan hệ giữa các biến và với nhãn" (p.4); atlantis Fig.2 histogram | `crop_a_02/features_by_crop.png` có sẵn | Thay Hình 3.5 (K theo nhãn, tr.26) | **Giữ** – thay thế, không thêm hình mới; lời bình phải đọc từ hình (chưa kiểm số ~200, ~17, ~22) |
| P8 Thảo luận | 4: main(3) 3.8 và 4.7 "Thảo luận" (p.5); Nhom01 3.6 (p.9); Hue paper 4.2; ceur "Results and Discussion" | test_predictions.csv, classification report | **Nặng**: ý 2 và 4 đã có ở 3.4.6 tr.41–42 (ba cách giải thích, bốn yếu tố lựa chọn) | **Giữ có điều kiện** – chỉ thêm ý 1 (mức sàn) và ý 3 (DT trên B); **bỏ lập luận "dải hẹp gần đối xứng → Gaussian gần đúng"** vì mâu thuẫn tr.42 (độ nhọn dư ≈ −1,2, gần phân bố đều) |
| P9 Thiết kế ứng dụng Ch.2 | 4: DL 2.3.2 "Kiến trúc CNN" (p.4); atlantis Fig.1 block diagram; farmer Fig.1–3 flow diagram; agroxai Fig.1 | app.py, demo_core.py, Hình 3.13 | Có: Hình 3.13 tr.45, 3.5 | **Giữ có điều kiện** – chỉ chuyển; ý "mẫu H02 yêu cầu kiến trúc" **không xác minh được** trong Huong_dan (không có từ "kiến trúc") |
| P10 Hạn chế riêng | 2: DL 3.5.4 "Hạn chế của đề tài" (p.5); main(3) 4.1.3 (hạn chế mô hình) | Đoạn hạn chế KẾT LUẬN | Có: KẾT LUẬN tr.47; Bảng 3.12 tr.35 | **Giữ có điều kiện** – chuyển và rút KẾT LUẬN, không nhân đôi |
| LC A\|B | 1: main(3) 4.1.1 "Đường cong học tập" (p.5) | knn_learning_curve.csv A,B (đã kiểm) | Thay Hình 3.9 tr.40 | **Giữ** – sửa câu độ lệch chuẩn |

## Số liệu sai / cần sửa
1. **P5**: lớp A có F1 < 1 ở ít nhất một mô hình gồm thêm **cotton** và **kidneybeans** (KNN: precision 0,952, recall 1,0, F1 0,976). Danh sách đúng: rice, jute, pigeonpeas, lentil, maize, mothbeans, blackgram, cotton, kidneybeans. B đúng.
2. **Lời bình learning curve A**: "độ lệch chuẩn giảm từ 0,01351 xuống 0,00111" sai trình tự. CSV: 0,00487 (352) → 0,01351 (704) → 0,00789 (1.056) → 0,00111 (1.408). Nên viết "dao động, lớn nhất 0,01351 ở 704 mẫu, còn 0,00111 ở 1.408 mẫu".
3. **P8 ý 2**: mâu thuẫn với báo cáo tr.42 (phân bố trong lớp không dạng chuông).
4. **P6**: lập luận log₂22 cần viết lại (xem bảng).
5. Mức sàn đúng (A 4,545%, F1 0,00395; B 8,260%, F1 0,00803) nhưng A mọi lớp đều 20/440 → "rice" chỉ là một lớp bất kỳ, nên ghi "mọi lớp 20 mẫu".

Đã khớp: jute 0,826/0,95; rice 0,941/0,80; GNB A rice recall 0,90, jute precision 0,909; DT B jackfruit 1,0/0,20, arecanut 0,556/1,0; DT A 0,9875/0,9784/0,3122/0,9785/0,9734; DT B 0,9842/0,9722/0,6059; RF A 0,9942–0,9943, B 0,9967–0,9982; GNB 0,9937/0,9994; fold KNN A và DT A; DT B fold 3 = 0,9690; LC A 0,95633/0,97284/0,98075/0,98366, mức tăng 1,65/0,79/0,29; B 25% 0,858.

## Tham khảo đã xác minh
- McNemar Q. (1947), Note on the Sampling Error of the Difference Between Correlated Proportions or Percentages, Psychometrika 12(2):153–157, DOI 10.1007/BF02295996 (api.crossref.org; Crossref hiện ghi nhà xuất bản CUP, DOI vẫn đúng).
- Dietterich T.G. (1998), Approximate Statistical Tests for Comparing Supervised Classification Learning Algorithms, Neural Computation 10(7):1895–1923, DOI 10.1162/089976698300017197 (api.crossref.org).

## Nguồn internet đã mở được
- https://api.crossref.org/works/10.1007/BF02295996
- https://api.crossref.org/works/10.1162/089976698300017197
- https://csdlkhoahoc.hueuni.edu.vn/data/2022/7/B-Tran_Ba_Thuan.pdf (Trần Bá Thuấn, ĐH Kinh tế Huế: mục 2 Tổng quan nghiên cứu, 3.2.6 trực quan hóa, ma trận nhầm lẫn/precision/recall p.8–11, 4.2 Thảo luận)
- https://jst.tnu.edu.vn/jst/article/view/12201 (chỉ đọc được tóm tắt; không đủ để đối chiếu cấu trúc)

Không mở được: ptithcm.edu.vn (lỗi chứng chỉ), jst.tnu.edu.vn bản PDF (lỗi phân tích). Không tìm thấy đồ án tiếng Việt công khai về khuyến nghị cây trồng; phần "nguồn làm tương tự" chủ yếu dựa vào 3 báo cáo trong máy và 4 bài báo cùng bộ dữ liệu.
