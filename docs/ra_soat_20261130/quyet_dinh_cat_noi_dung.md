# Quyết định cắt/rút — vai giảng viên chấm, duyệt in (bản nhom08m.pdf hiện tại, 69 tr. PDF)

Căn cứ: đọc toàn văn `ML_text_v7.txt` + đo khung hình bằng PyMuPDF (1 dòng in ≈ 19,5 pt; ~36 dòng/trang). Số trang = trang in. Số bảng/hình theo bản HIỆN TẠI.
Không đề xuất ngược các mục người dùng đã chốt (Lời cảm ơn, PL A/B, Bảng 2.4 hai nhóm, Bảng 3.8 đối chiếu, Hình 2.2, Hình 3.17, McNemar/η² ở 2.5.2, không thêm cấu hình máy).

## B — đề xuất "nên bỏ"

| Mã | Hiện trạng (trang in) | Quyết định | Lý do (1 câu) | Tiết kiệm (dòng) | Tin cậy |
|---|---|---|---|---|---|
| B1 | Còn, tr.18 "các ô chưa có thông tin… ghi “-”" | Bỏ (chỉ vế này; giữ câu "Nguồn không nêu đơn vị của N, P, K") | Giải thích ký hiệu bảng; giới hạn đơn vị vẫn giữ ở câu trước | 1 | Cao |
| B2 | Không còn | Đã xử lý | — | 0 | — |
| B3 | Còn, tr.17 câu SHA-256 | Rút gọn thành mệnh đề "(đã đối chiếu mã băm SHA-256)" | Bằng chứng nguồn gốc có giá trị nhưng không cần cả câu | 1 | TB |
| B4 | Một phần, tr.17 "có siêu dữ liệu ghi phiên bản 1" | Rút gọn: bỏ "ghi phiên bản 1" | Câu "hai việc khác nhau" đã bỏ; còn chi tiết metadata vụn | 0–1 | Cao |
| B5 | Còn, tr.21 "Khi khoảng cách bằng 0, thư viện…" | Bỏ | Chi tiết cài đặt thư viện; ý F1 train = 1 đã giải thích ở 3.3.1 | 2 | Cao |
| B6 | Còn, tr.21 câu predict_proba | Bỏ câu predict_proba, giữ định nghĩa điểm lớp | 3.5.2 cần định nghĩa điểm lớp, không cần tên hàm | 1–2 | Cao |
| B7 | Còn, mục 3.1.2 (tr.26) | Bỏ mục; câu "F1 train là trung bình trên phần train của fold" thành ghi chú dưới Bảng 3.5; 3.1.3→3.1.2, sửa "(mục 3.1.3)" ở 2.5.1 | Quy ước đã có ở 2.5.2 và tiêu đề cột | 6 | Cao |
| B8 | Còn, 3.1.3 | Rút gọn: giữ môi trường + 1 câu "chạy lại cho A và B, mọi chỉ số trùng khớp, chỉ thời gian đổi" | Tái lập là điểm cộng nhưng phần "mỗi lần chạy là…/đối chiếu với kết quả đã lưu" là nhật ký | 3 | Cao |
| B9 | Còn, tr.32 | Bỏ | Quy ước hiển nhiên | 1–2 | Cao |
| B10 | Còn, tr.32 đoạn sau minh họa StandardScaler | Bỏ | Tính chất định nghĩa z-score; lại lệch số với Bảng 3.2 (36,852 vs 36,86) | 4 | Cao |
| B11 | Không còn | Đã xử lý | — | 0 | — |
| B12 | Còn, Bảng 2.6 (tr.23) | Bỏ bảng + vế "các bước… liệt kê trong Bảng 2.6" | Đã đối chiếu ảnh tr.23: Hình 2.2 (giữ) chứa đủ 5 bước, dữ liệu dùng ở mỗi bước | 8 | Cao |
| B13 | Còn, Hình 3.1 (tr.26, ~190 pt) | Bỏ hình, giữ câu "Cả 22 lớp của A đều có 80 mẫu train" | 22 cột cao bằng nhau = một câu; số đã có ở Bảng 3.1 | 11 | Cao |
| B14 | Còn, Hình 3.11 (tr.43, ~240 pt) + đoạn "Trục ngang… nat" | Bỏ hình; "đơn vị nat" vào tiêu đề Bảng 3.14; giữ câu "căn cứ thử loại pH và temperature" | Trùng cột A của Bảng 3.14 (bảng có cả A, B) | 14 | Cao |
| B15 | Còn, nay là **Bảng 3.19** (tr.47) | Bỏ; câu đầu 3.4.6 dẫn "kết quả ở Bảng 3.5, 3.7"; giữ Hình 3.14 | Mọi số trùng Bảng 3.5 + 3.7, chính văn bản thừa nhận "kết quả test không đổi"; Hình 3.14 vẽ lại cùng số và có cả DT | 10 | Cao |
| B16 | Còn, nay là **Bảng 3.9** cặp nhãn (tr.37) | **Giữ** (có thể bỏ dòng B, đã nói trong lời) | Ma trận 22×22 in nhỏ khó đọc; bảng là bằng chứng gọn cho rice–jute và "8/10 lỗi liên quan jute, lentil, blackgram" được dẫn ở 3.2.4, 3.4.1 | 0–1 | TB |
| B17 | Còn, nay Bảng 3.21 dòng "Đổi bộ dữ liệu…" | Bỏ dòng, sửa "Cả năm trường hợp" → "bốn" | Chi tiết giao diện vụn | 2 | TB |
| B18 | Còn, nay Bảng 3.18 cột "Nhãn khớp vét cạn" | Bỏ cột | Cột hằng 100%, câu sau bảng đã nói | ~0,5 | TB |
| B19 | Một phần, tr.15 "Bảng và hình… phải tương ứng với đầu ra đã lưu." | Bỏ | Quy tắc viết báo cáo, không phải lý thuyết | 1 | Cao |
| B20 | Không còn | Đã xử lý | — | 0 | — |
| B21 | Còn, tr.20 | Bỏ | "Để dễ quan sát… chỉ biểu diễn hai đặc trưng" đã hàm ý | 1 | TB |
| B22 | Còn, tr.48 | Bỏ vế "Giá trị p được tính bổ sung…"; giữ "so sánh theo fold chỉ mang tính mô tả" | Nhật ký | 1 | Cao |
| B23 | Còn, nay Bảng 3.20 dòng schema_version | Bỏ dòng; giữ Bảng 3.20 ở thân bài | Vô nghĩa với người đọc; còn bảng gói mô hình là phần triển khai cần có | 2 | Cao |

## R — đề xuất "rút gọn"

| Mã | Hiện trạng | Quyết định | Lý do | Tiết kiệm | Tin cậy |
|---|---|---|---|---|---|
| R1 | Còn ở tr.19 (nguyên tắc), tr.28 ("cần được xem theo nhãn…"), tr.31 (bằng chứng); tr.32 đã thành dẫn mục | Rút: bỏ câu tr.28 | Giữ nguyên tắc 2.2.3 + bằng chứng Hình 3.7 | 2 | Cao |
| R2 | Còn 2 lần trong 3.3.1 (tr.33–34) + 1 vế ở 3.4.5 | Rút: gộp thành một lần ở 3.3.1 (bỏ câu "Với KNN trên A, điểm 1… chủ yếu do cách tính điểm train" hoặc câu trước) | Lặp trong cùng mục | 2 | Cao |
| R3 | Còn: cấu hình ở Bảng 3.5 (cột cuối), 3.6, 3.11, lời 3.4.2 | Rút: ô Điều chỉnh-7 của Bảng 3.11 ghi "cấu hình ở Bảng 3.6"; bỏ dòng "KNN tối ưu" của Bảng 3.11 thay bằng 1 câu | Lặp ≥4 lần; tên "KNN tối ưu" định nghĩa được bằng 1 câu | 8 | Cao |
| R4 | Còn, tr.41 | Rút còn 1 mệnh đề dẫn 2.5.1 | Lặp quy trình | 1–2 | Cao |
| R5 | Còn, tr.42 | Bỏ câu "Điểm đạt cao nhất tại k = 3… StandardScaler thấp nhất"; giữ câu 0,00062 | Lặp đoạn ngay trên | 2 | Cao |
| R6 | Còn, tr.43 | Rút còn 1 câu dẫn Bảng 3.11 | Đọc lại Bảng 3.11 | 2 | Cao |
| R7 | Lần 2 đã thành dẫn mục | Đã xử lý | — | 0 | — |
| R8 | Không còn | Đã xử lý | — | 0 | — |
| R9 | Còn: Hình 3.12 + Bảng 3.15 + 3.16 | Rút: bỏ Hình 3.12 + đoạn mô tả; câu "ĐC-7 vs BĐ-5 chênh 0,00200 < SD" chuyển vào đoạn sau Bảng 3.16 | Ba lớp cho một kết quả; Bảng 3.16 (Δ) là phần chiều sâu cần giữ | 13 | Cao |
| R10 | Còn: Hình 3.13 + Bảng 3.17 | **Giữ cả hai** | Learning curve là phân tích chiều sâu; hình chỉ có B, bảng là nơi duy nhất có số A | 0 | TB |
| R11 | Còn, tr.37 | Rút: giữ nhận định, bỏ đếm lại từng ô | Đọc lại Bảng 3.10 | 2 | Cao |
| R12 | Còn, tr.38 | Rút: bỏ lặp "98,53%/0,94745", giữ recall 0,20, F1 0,333 và câu giải thích chênh Accuracy–F1 | Số đã có ở Bảng 3.7 | 1 | TB |
| R13 | Còn 4–5 nơi | Rút: bỏ câu tr.38 "Các lớp arecanut… mỗi mẫu sai làm recall giảm 0,2" | Trùng ý câu jackfruit ngay trước và 3.1.1 | 2 | TB |
| R14 | Còn ở 3.3.2, 3.6, KL (Mở đầu chỉ dẫn mục) | Giữ (Mở đầu xử lý theo R29) | Giới hạn quan trọng; các lần nhắc đã ngắn | 0 | Cao |
| R15 | Còn ở Mở đầu, 2.1, KL | Rút: bỏ "Đơn vị quan sát là một bản ghi trong dữ liệu" ở Mở đầu | Lặp; Mở đầu không ảnh hưởng số trang | 0 (tr. ix) | TB |
| R16 | Còn tr.35 "KNN tiếp tục là thuật toán chính…" và 3.4.6 | Rút: bỏ câu tr.35 | Giữ một lần ở 3.4.6 | 1 | Cao |
| R17 | Còn rải rác | Rút có chọn lọc (3.4.1 "Cấu hình này được đánh giá trên cùng năm fold…", 3.4.5 câu dẫn) | Lặp quy trình | 2 | TB |
| R18 | Còn, tr.17 | Bỏ câu ở 2.1 | Trùng 2.5.2 | 1 | Cao |
| R19 | Còn ở 2.2.4, 3.1.1 ("Kiểm tra cách chia…"), 3.2.4 ("mỗi nhóm chỉ có một bản ghi…") | Rút: giữ 2.2.4 (kể cả câu "chia theo nhóm tương đương chia theo dòng" — trung thực); bỏ câu ở 3.2.4, rút câu ở 3.1.1 | Lặp | 3 | Cao |
| R20 | Còn, tr.18–19 | Rút nhẹ câu "Mã kiểm tra tệp có đúng tám cột…"; giữ câu "làm tròn chỉ để xác định nhóm" | Câu sau là làm rõ cần thiết | 1 | TB |
| R21 | Còn, 2.3.3 + 3.4.5 | Rút: 2.3.3 còn 1 câu ("cố định vét cạn; so sánh thời gian ở 3.4.5"); 3.4.5 giữ | Lặp | 2 | TB |
| R22 | Còn, tr.47 | Rút còn "trung vị năm lần lặp" | Chi tiết đo | 0–1 | TB |
| R23 | Không còn | Đã xử lý | — | 0 | — |
| R24 | Còn, tr.49 (độ nhọn dư) | **Giữ** | Là bằng chứng cho lập luận "NB vẫn tốt dù phân bố không chuông" — chiều sâu; PL B có nhắc | 0 | TB |
| R25 | Còn tr.33, tr.41 | **Giữ** | Giải thích minh bạch lựa chọn khi hòa điểm, chỉ ½ câu mỗi chỗ | 0 | TB |
| R26 | Còn: ví dụ rice ở 3.5.2, sau Hình 3.15, Bảng 3.21; quy tắc đầu vào lặp 2.2.3 | Rút: 3.5.2 dẫn "miền giá trị như mục 2.2.3"; bỏ đoạn sau Hình 3.15 (tr.51); thống nhất "rice" | Lặp | 3 | Cao |
| R27 | Còn 2 chú thích (2.5.2, 3.2.2); chú thích thứ 3 mất nếu bỏ B10 | Đã xử lý (qua B10) | Hai chú thích còn lại khác ngữ cảnh, ngắn | 0 | TB |
| R28 | Còn: 3.6 (~14 dòng) lặp số với KL | Rút 3.6 còn ~6 dòng, không lặp số | Lặp số liệu | 7 | Cao |
| R29 | Còn, Mở đầu | Rút: bỏ câu dẫn mục 3.2.4/3.3.2 | Mục lục bằng lời; không đổi số trang | 0 (tr. ix) | Cao |
| R30 | Còn, tr.16 | Rút: bỏ vế "còn T ở số mũ là phép chuyển vị" (viết xᵢ dạng hàng hoặc giữ ᵀ không chú thích) | Tự gây nhập nhằng | 0–1 | TB |
| R31 | Còn tr.36, 42, 48 | Rút nhẹ câu đọc Hình 3.10; **giữ** "trục tung bắt đầu từ 0,90" ở Hình 3.14 (trung thực) và "(hàng là nhãn thật…)" | Chỉ câu tr.42 dài | 1 | TB |
| R32 | Còn, tr.22 | Rút: giữ "seed 42", bỏ phần còn lại | Lặp Bảng 2.5 | 1–2 | Cao |
| R33 | Còn, tr.21 | Rút còn 1 câu dẫn bảng (giữ Bảng 2.4 hai nhóm) | Lặp nội dung bảng | 1–2 | Cao |
| R34 | Còn: Bảng 2.2, 3.1, 3.3 lặp 2.200/1.796/1.693/7/22/19 | Rút: Bảng 3.1 bỏ 5 dòng đầu (tệp, ban đầu, trùng, số đặc trưng; giữ "sau loại trùng", "số lớp" làm mốc); rút câu dẫn 3.1.1 | Trùng ba bảng | 12 | Cao |
| R35 | Còn, Hình 3.5 (tr.29, ~258 pt) | Bỏ hình, giữ 1–2 câu so sánh B với A (số đã ở Bảng 3.2) | B ≈ tập con A (88%), phân bố gần như A; hình chỉ vẽ một biến | 14 | Cao |

## C — Chương 1

| Mã | Hiện trạng | Quyết định | Lý do | Tiết kiệm | Tin cậy |
|---|---|---|---|---|---|
| C1 | Còn: Hình 1.1 (~186 pt), Hình 1.2 (~208 pt) + đoạn | Bỏ hai hình, rút đoạn bán/tự giám sát/tăng cường còn ~3 câu; giữ Bảng 1.1 | Không liên quan bài toán phân loại có giám sát; Bảng 1.1 đã đủ phân biệt | 25 | TB–Cao |
| C2 | Bảng 1.1–1.3 | Giữ bảng; rút lời văn qua C3–C7 | Bảng 1.3 (thông tin học từ train) nối thẳng với kiểm soát rò rỉ — có giá trị | 0 | TB |
| C3 | Còn, tr.3–4 | Bỏ | Hiển nhiên | 6 | Cao |
| C4 | Còn, tr.4 | Rút còn 1–2 câu (giữ ý đại diện — liên quan giới hạn "thiếu địa điểm") | Ví dụ dài | 2 | TB |
| C5 | Còn, tr.5 | Rút còn 1 câu | Đọc hình nguồn quá kỹ | 3 | Cao |
| C6 | Còn, tr.8–9 | Rút ("Giá trị âm…", cột hằng 2 lần, "Dữ liệu mới vẫn dùng 50 và 200…") | Hiển nhiên/lặp | 4 | Cao |
| C7 | Còn, tr.9–10 | Rút còn 2 câu (bỏ ví dụ A/B/C) | Dữ liệu không có đầu vào phân loại | 6 | Cao |
| C8 | Còn, tr.12–13 | Rút: bỏ ví dụ 10/8/6 và câu "Trung bình cho phép xem…" | KNN không tối ưu mất mát; giữ khái niệm tham số/siêu tham số, ba vai trò tập dữ liệu | 3 | TB |
| C9 | Còn, tr.14 | Rút: bỏ 2 câu chính quy hóa, rút mô tả trục | Chính quy hóa không dùng | 3 | Cao |
| C10 | Còn, tr.15 | Rút còn 1 câu | Ví dụ minh họa dài | 3 | Cao |
| C11 | Hai bảng phân công (iv–v) | Giữ | Mẫu khoa/báo cáo mẫu có cả hai; tiền văn bản, không tính phần chính | 0 | TB |
| C12 | CSV 1 lần, TP/FP/FN 1 lần, DL 0 lần trong thân (chỉ "Học sâu (DL)" ở 1.1.1) | Rút: bỏ CSV, DL; giữ NIST (6 lần); TP/FP/FN giữ (ký hiệu công thức 2.6) | Từ viết tắt ít dùng | 0 (tr. vi) | TB |
| C13 | Còn, tr.38 | Giữ | Bằng chứng cụ thể cho chồng lặp A–B gây cùng lỗi | 0 | Cao |
| C14 | Còn, tr.40 | Rút: dẫn mục 3.4.5, bỏ số 0,85795/0,05272 | Dẫn sớm + bằng chứng yếu (25% không phân tầng) | 2 | Cao |
| C15 | Còn, Mở đầu | Giữ | Khai báo nguồn hình mượn là thiện chí, không tốn trang | 0 | TB |

## Tổng hợp ước lượng

- Bỏ (thân bài, trừ C1): ≈ 95 dòng; C1 ≈ 25 dòng.
- Rút gọn: ≈ 65 dòng (Ch.2–3) + ≈ 32 dòng (Ch.1).
- Tổng ≈ 215 dòng ≈ 6 trang lý thuyết; trừ hao ngắt trang/hình trôi → **thực tế ≈ 5 trang**.
- Kết quả dự kiến: Ch.1 15 → ~13 tr.; Ch.2 9 → ~8; Ch.3 30 → ~27. Phần chính (Ch.1–KL) 55 → **~50 trang in**; tổng quyển 69 → **~64 trang PDF**. Đạt khung 50–55 / 60–65.
- Nếu muốn phần chính dư ra (~51 tr.), giữ lại C1 (Hình 1.1–1.2) — đây là mục thấp ưu tiên nhất trong danh sách bỏ.

## Việc kéo theo khi áp
- Đánh số lại: Hình 3.x (bỏ 3.1, 3.5, 3.11, 3.12 → Hình 3.17 thành 3.13), Hình 1.x (nếu bỏ 1.1–1.2), Bảng 3.19 bỏ → 3.20/3.21 thành 3.19/3.20; Phụ lục A dẫn "Bảng 3.20" phải sửa; mục 3.1.3 → 3.1.2 (sửa dẫn ở 2.5.1); cập nhật danh mục hình/bảng, mục lục.
- Bảng 3.21: "Cả năm trường hợp" → "bốn" nếu bỏ dòng B17.
- Tùy chọn (TB, chưa tính): bỏ Bảng 3.6 vì cột "Cấu hình được chọn" của Bảng 3.5 đã ghi đủ (~8 dòng).
