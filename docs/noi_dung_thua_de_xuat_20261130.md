# Rà soát nội dung thừa/thiếu — nhom08m.pdf (bản v5, 66 tr. PDF)

Vai: giảng viên phản biện kiêm biên tập học thuật. Chỉ đọc. Số trang = trang in (số ở chân trang); "dòng" = dòng in (~85 ký tự).

## (a) Khung chuẩn rút ra từ các nguồn tham chiếu

| Phần | Mức chi tiết thường gặp | Nguồn |
|---|---|---|
| Mô tả dữ liệu | 1 đoạn + 1 bảng "Thông tin bộ dữ liệu" (tên, nguồn, giấy phép: **một dòng**, quy mô). Giấy phép ghi một câu, không giải thích thêm. | main Bảng 2.3 (tr.10); CEUR §2.1 (1 đoạn: 2.200 mẫu, 22 lớp, 7 đặc trưng, nguồn Kaggle); farmer (1 đoạn) |
| Từ điển dữ liệu | Bảng Cột / Ý nghĩa / Đơn vị (/miền giá trị do nhóm đo). Nêu nguồn của đơn vị một câu. | main Bảng 2.4 |
| Siêu tham số mô hình | Bảng 2–3 cột: **Mô hình \| (Lý do) \| Tiền xử lý và siêu tham số**; không gian tìm kiếm ghi bằng **lời/gạch đầu dòng**; cấu hình tốt nhất ở bảng riêng **Mô hình \| Siêu tham số \| giá trị**. Số fold, tiêu chí, refit **ghi trong lời văn "Quy trình huấn luyện"**, không nằm trong bảng siêu tham số. | main Bảng 3.2 (tr.37), §4.3 + Bảng 4.3 (tr.53–54); CEUR Table 5 "Classifier \| Hyperparameter" (chỉ giá trị chọn); DL Bảng 2.9 "Thiết lập \| Giá trị" (chỉ thiết lập huấn luyện) |
| Quy trình | **Một** hình quy trình **hoặc** một danh sách bước, không cả hai trùng nội dung. | main §3.3 (danh sách 4 bước); DL Hình 2.11 + Bảng 2.10 (bảng nêu yếu tố chung/khác, không lặp hình) |
| Môi trường | Bảng ngắn: phần cứng, ngôn ngữ/thư viện, mã nguồn, seed; hoặc 1–2 câu (thời gian chạy, số luồng, tái lập). | n01 Bảng 3.1 (tr.42); main tr.38 (2 câu) |
| Kết quả | Mỗi số liệu xuất hiện một lần ở bảng chính; hình dùng để thể hiện xu hướng, không lặp bảng; có bảng đối chiếu với công trình khác. | n01 Bảng 1.6, 3.6; CEUR Tables 4–6; main Bảng 3.3–3.4 |

## (b) Phát hiện

### NÊN BỎ (giải thích quy ước/ký hiệu hiển nhiên, nhật ký, chi tiết thư viện, bảng/hình trùng)

| # | Trang | Trích | Lý do | Đề xuất | Tiết kiệm |
|---|---|---|---|---|---|
| B1 | 18 | "các ô chưa có thông tin trong Bảng 2.3 được ghi “-”" | Giải thích quy ước trình bày | Bỏ câu; tốt hơn: bỏ cột "Đơn vị", ghi đơn vị trong cột Ý nghĩa ("Nhiệt độ (°C)") → không còn ô "-" | 1 + ~3 dòng bảng |
| B2 | 18 | "Các kiểm tra trong mã chỉ xác nhận kiểu và miền giá trị đã đặt ra." | Rào đón, không thêm thông tin | Bỏ | 1 |
| B3 | 17 | "Đối chiếu mã băm SHA-256 xác nhận cả hai tệp dữ liệu của nhóm khớp từng byte…" | Nhật ký kiểm tra | Bỏ (hoặc ½ câu trong Phụ lục A) | 2 |
| B4 | 17 | "Giấy phép của kho và hồ sơ của bộ dữ liệu gốc là hai việc khác nhau." + "có siêu dữ liệu ghi phiên bản 1" | Mô tả siêu dữ liệu/giấy phép quá kỹ; main chỉ ghi 1 dòng giấy phép | Bỏ câu; giữ "Kho MIT [10]; bản Kaggle Apache 2.0 [11]" | 2 |
| B5 | 21 | "Khi khoảng cách bằng 0, thư viện chỉ dùng những láng giềng có khoảng cách 0… tránh chia trực tiếp cho 0" | Chi tiết cài đặt thư viện | Bỏ; ý cần thiết (F1 train = 1 do mẫu tự khớp) đã có ở 3.3.1 | 2 |
| B6 | 21 | "Hàm dự đoán xác suất của thư viện (predict_proba) trả về các điểm theo lớp…" | Tên hàm thư viện, lặp ý câu trước | Thay bằng công thức điểm lớp (2.5) một dòng | 2 |
| B7 | 26 | Toàn bộ **3.1.2 Quy ước trình bày kết quả** ("Kết quả… ghi dạng trung bình ± SD… Kết quả trên tập test nằm ở Bảng 3.7…") | Giải thích quy ước; nội dung đã có ở 2.5.2 và tiêu đề cột bảng | Bỏ mục; câu "F1 train = trung bình trên phần train của fold" chuyển thành ghi chú dưới Bảng 3.5 | 5 + tiêu đề |
| B8 | 26 | "Notebook được chạy lại lần lượt cho bộ A và bộ B với cùng cấu hình; mọi chỉ số… trùng khớp với lần chạy trước, chỉ thời gian đo thay đổi" + "Mỗi lần chạy là một lượt thực thi toàn bộ notebook… Các bảng được đối chiếu với kết quả đã lưu…" | Nhật ký chạy lại | Rút còn 1 câu: "Chạy lại notebook cho kết quả trùng khớp (trừ thời gian)." | 4 |
| B9 | 32 | "Một dòng có thể mang nhiều cờ, nên tổng số cờ theo cột có thể khác số dòng bị gắn cờ." | Quy ước hiển nhiên | Bỏ | 1–2 |
| B10 | 32 | Đoạn "Sau minh họa StandardScaler, trung bình từng cột… gần 0 và độ lệch chuẩn bằng 1… N trên A đổi từ 50,548 và SD 36,852 thành 0 và 1…" | Tính chất định nghĩa của z-score (đã có ở 1.3.3); lại gây lệch với Bảng 3.2 (36,86 vs 36,852 do mẫu số n/n−1) | Bỏ; nếu cần "so sánh trước–sau" thì dùng phân bố lớp B trước/sau loại trùng (1.796 → 1.693) | 4 |
| B11 | 37 | "Ma trận nhầm lẫn của KNN trên tập test B chỉ có một ô ngoài đường chéo nên không được trình bày thành hình riêng." | Giải thích vì sao không có hình | Bỏ | 2 |
| B12 | 23 | **Bảng 2.6** "Các bước thực nghiệm và dữ liệu sử dụng" | Trùng hoàn toàn Hình 2.2 (đã đối chiếu ảnh tr.23: hình đã ghi chia tập, 5 fold, chọn F1, đánh giá test) và lời văn 2.2.4, 2.5.1 | Bỏ bảng, giữ Hình 2.2 (chuẩn DL/main: một hình hoặc một danh sách) | ~10 |
| B13 | 26 | **Hình 3.1** (22 cột cùng cao 80) | Thông tin = một câu "mỗi lớp 80 mẫu train" (đã có ở tr.25, 26); hình chiếm ~⅓ trang, nhãn trục tiếng Anh | Bỏ hình, giữ câu | ~12 |
| B14 | 41–42 | **Hình 3.11** MI bảy đặc trưng A + đoạn "Trục ngang… đơn vị nat. pH… khoảng 0,71, chưa bằng một nửa…" | Trùng cột A của Bảng 3.13 | Bỏ hình (giữ bảng có cả A và B) hoặc bỏ cột A khỏi bảng; câu "đơn vị nat" chuyển vào tiêu đề bảng | ~15 |
| B15 | 46 | **Bảng 3.18** | Mọi số đã có ở Bảng 3.5 (CV) và 3.7 (test); văn bản tự thừa nhận "KNN tối ưu trùng với cấu hình KNN đã chọn ở mục 3.3.1 nên kết quả test không đổi"; Hình 3.14 cũng vẽ lại cùng số | Bỏ Bảng 3.18, dẫn Bảng 3.5, 3.7; giữ Hình 3.14 hoặc ngược lại (không giữ cả ba) | ~14 |
| B16 | 36 | **Bảng 3.8** "Những cặp nhãn KNN dự đoán sai" | Đọc trực tiếp từ Hình 3.8; cột KNN của Bảng 3.9 cũng chứa cùng thông tin | Bỏ; nếu cần cặp nhầm thì thêm cột "nhầm thành" vào Bảng 3.9 (chỉ lớp có lỗi) | ~10 |
| B17 | 51 | Bảng 3.20 dòng "Đổi bộ dữ liệu sau khi lấy mẫu test → Thông báo nhãn thật của mẫu cũ được ẩn" | Chi tiết giao diện vụn | Bỏ dòng | 2 |
| B18 | 46 | Bảng 3.17 cột "Nhãn khớp vét cạn" (toàn 100%) | Cột hằng; câu sau bảng đã nói "Ba cách tìm cho cùng… nhãn" | Bỏ cột | — (thu hẹp bảng) |
| B19 | 15 | "Bảng và hình trong báo cáo phải tương ứng với đầu ra đã lưu. Khi chưa thực hiện thí nghiệm, phương pháp dự kiến và kết quả thực tế phải được phân biệt…" | Quy tắc viết báo cáo, không phải lý thuyết | Bỏ | 3 |
| B20 | 7 | "Hai hình không công bố hệ số Pearson cụ thể." | Nhận xét meta về hình nguồn | Bỏ | 1 |
| B21 | 20 | "Mô hình của đề tài dùng đủ bảy đặc trưng." (sau Hình 2.1) | Hiển nhiên | Bỏ | 1 |
| B22 | 47–48 | "Giá trị p được tính bổ sung từ dự đoán trên tập test trong kết quả đã lưu" | Nhật ký | Bỏ vế đầu | 1 |
| B23 | 49 | Bảng 3.19 dòng "schema_version — Phiên bản cấu trúc gói, hiện là 1" | Chi tiết kỹ thuật vô nghĩa với người đọc | Bỏ dòng; cả Bảng 3.19 có thể chuyển Phụ lục A | 2 (hoặc ~12 nếu chuyển) |

### NÊN RÚT GỌN (lặp ý giữa các mục, câu rào đón dài)

| # | Trang | Trích | Lý do | Đề xuất | Tiết kiệm |
|---|---|---|---|---|---|
| R1 | 19, 28, 31, 32 | "Mẫu bị gắn cờ vẫn được giữ…" (19); "Nhóm K cao cần được xem theo nhãn cây trước khi quyết định giữ hay loại" (28); "các điểm K cao bị IQR gắn cờ được giữ lại" (31); "Nhóm K cao phù hợp với phân bố apple/grapes…, nên các mẫu này được giữ lại" (32) | Cùng một quyết định nêu 4 lần | Nêu nguyên tắc ở 2.2.3, bằng chứng một lần ở 3.2.3 (Hình 3.7); bỏ ở 28 và 32 | 4 |
| R2 | 33, 34, 45 | Giải thích F1 train = 1 của KNN do trọng số distance: tr.33 (3 dòng), tr.33–34 ("điểm 1 trên tập train chủ yếu do trọng số theo khoảng cách"), tr.45 ("luôn bằng 1 do trọng số distance") | Lặp 3 lần | Giữ một lần ở 3.3.1 | 4 |
| R3 | 34, 38, 40, 41, 43 | Cấu hình A "k = 3, Manhattan, distance, thang gốc" / B "k = 5, Euclidean, uniform, MinMax" ghi ở Bảng 3.6, Bảng 3.10, Bảng 3.11, lời văn tr.40, tr.41, tr.43 | Lặp ≥5 lần | Giữ Bảng 3.6; Bảng 3.10 ô cấu hình Điều chỉnh-7 ghi "xem Bảng 3.6"; bỏ dòng "KNN tối ưu" trong Bảng 3.10 (thay bằng một câu "KNN tối ưu = Điều chỉnh-7") | 8–10 |
| R4 | 40 | "Không gian 162 cấu hình trong Bảng 2.4 được khảo sát bằng tìm kiếm lưới trên năm fold… chọn theo F1 macro trung bình. Tập test không tham gia bước này." | Lặp 2.3.3, 2.5.1 | Một mệnh đề dẫn về mục 2.5.1 | 2 |
| R5 | 41 | "Điểm đạt cao nhất tại k = 3 rồi giảm dần… Manhattan và giữ thang gốc cho điểm cao nhất, StandardScaler thấp nhất." | Lặp đoạn ngay trên (tr.40) | Bỏ; giữ câu distance–uniform 0,00062 | 2 |
| R6 | 42–43 | "Bốn biến thể trong Bảng 3.10 được so sánh… Ban đầu-7 là…; Điều chỉnh-7 là…; Ban đầu-5 và Điều chỉnh-5 bổ sung…" | Đọc lại Bảng 3.10 | Một câu dẫn Bảng 3.10 | 3 |
| R7 | 42, 44 | "N và temperature chênh nhau rất ít (1,002 và 0,996), nên tập đặc trưng… có thể khác nhau giữa các fold" | Lặp 2 lần | Giữ ở 3.4.4 | 2 |
| R8 | 41 | "Bộ chọn được đặt trong chuỗi xử lý nên được fit lại trên phần train của từng fold. Nhãn của phần kiểm định của fold không được dùng khi chọn đặc trưng." | Câu 2 = hệ quả câu 1 | Bỏ câu 2 | 1 |
| R9 | 43–44 + Hình 3.12 | Hình 3.12 vẽ lại 4 dòng B của Bảng 3.14; Bảng 3.15 là hiệu số của Bảng 3.14 | Ba lớp trình bày một kết quả ablation | Giữ Bảng 3.14 + 3.15 (như main Bảng 4.4), bỏ Hình 3.12 và đoạn mô tả hình (hoặc giữ hình, gộp 3.15 thành cột Δ trong 3.14) | ~14 |
| R10 | 45 + Hình 3.13 | Bảng 3.16 (dòng B) và Hình 3.13 cùng số | Trùng một phần | Cân nhắc: giữ hình, bảng chỉ giữ A; hoặc giữ bảng, bỏ hình | 5–12 |
| R11 | 36–37 | "Trên tập test A, KNN sai 10 mẫu, Decision Tree sai 9, Random Forest sai 3 và Gaussian NB sai 2. Rice… (lần lượt 4, 2, 1 và 1)…" | Đọc lại Bảng 3.9 từng ô | Giữ nhận định (rice khó chung; pigeonpeas/maize chỉ KNN sai), bỏ số đã có | 3 |
| R12 | 37 | "Theo Hình 3.9, Decision Tree B sai năm mẫu, gồm bốn jackfruit…" + "Accuracy… 98,53%, F1 macro… 0,94745" | Số đã có ở Bảng 3.7, 3.9 | Giữ recall 0,20 / F1 0,333 của jackfruit, bỏ phần lặp | 2 |
| R13 | 25, 37, 40, Kết luận | Lớp nhỏ B (arecanut, groundnut, jackfruit, sugarcane) "3–5 mẫu/fold", "năm mẫu test", "19–20 mẫu train" | Lặp 4 nơi | Nêu một lần ở 3.1.1 (Bảng 3.1 đã có "3–24"), các nơi khác dẫn lại | 3 |
| R14 | ix, 34, 52, 53 | Tập test đã dùng trong phát triển (Mở đầu, 3.3.2, 3.6, KẾT LUẬN) | Giới hạn quan trọng — giữ, nhưng 4 lần là thừa | Giữ ở 3.3.2 (chi tiết) và KẾT LUẬN (một dòng hạn chế); bỏ ở Mở đầu và 3.6 | 3 |
| R15 | ix, 16, 19, 53 | Thiếu địa điểm/thời điểm; "Đơn vị quan sát là một bản ghi" (ix và 16) | Lặp | Giữ ở 2.1 và KẾT LUẬN | 2 |
| R16 | 19, 34, 47–48 | "Đây là lựa chọn để nghiên cứu, chưa phải kết luận KNN tốt hơn…"; "KNN tiếp tục là thuật toán chính… theo đề tài"; "Vì đề tài nghiên cứu phương pháp KNN…" | Rào đón lặp 3 lần | Giữ một lần ở 3.4.6 (lựa chọn mô hình cuối) | 2 |
| R17 | 16, 17, 22–24 | "cùng năm fold"/"cùng các fold"/"seed 42" xuất hiện ~18 lần | Lặp quy trình | Nêu ở 2.2.4/2.5.1; chương 3 chỉ dẫn lại khi khác | 3–5 |
| R18 | 17 / 24 | "F1 macro dùng để chọn cấu hình, Accuracy cho biết thêm tỷ lệ dự đoán đúng" (17) ≈ tr.24 | Lặp | Bỏ ở 2.1 | 2 |
| R19 | 19 | "Một bước kiểm tra tự động xác nhận… không có nhóm chung…; Sau khi loại bản ghi trùng, mỗi nhóm chỉ còn một dòng, nên… chia theo nhóm cho kết quả tương đương…; bước này được giữ để phòng…" và lặp ở tr.25 ("Kiểm tra cách chia cho thấy…") và tr.32 ("mỗi nhóm chỉ có một bản ghi và một nhãn") | Nhật ký + lặp; người đọc chỉ cần biết cách chia | 2.2.4: 2 câu (chia 80/20 phân tầng, seed 42; StratifiedGroupKFold 5 fold, nhóm = đầu vào trùng). Bỏ ở 25 và 32 | 5 |
| R20 | 18–19 | "Mã kiểm tra tệp có đúng tám cột, chuyển bảy đầu vào sang số và thống nhất nhãn bằng cách bỏ khoảng trắng thừa…"; "Việc làm tròn chỉ dùng để xác định nhóm; bảy giá trị… được giữ nguyên." | Chi tiết cài đặt | Gộp thành 1–2 câu quy tắc | 2 |
| R21 | 21 / 46 | Đoạn KD-Tree/Ball-Tree/brute ở 2.3.3 và lại ở 3.4.5 ("giữ cách vét cạn để thống nhất…") | Lặp; "cách tìm láng giềng" không ảnh hưởng kết quả | Giữ 1 câu ở 2.3.3; 3.4.5 phần thời gian rút còn 3–4 dòng + Bảng 3.17 thu gọn (bỏ cột hằng, bỏ "ms/mẫu" hoặc "cả lô") | 4–6 |
| R22 | 46 | "lấy trung vị của năm lần lặp, mỗi lần đổi ngẫu nhiên thứ tự ba cách" | Chi tiết đo | Giữ "trung vị 5 lần" | 1 |
| R23 | 46–47 | "độ lệch chuẩn qua fold (0,00111) đo dao động giữa các fold, không phải sai số lấy mẫu của tập test, nên không dùng để so sánh ở đây" | Rào đón phương pháp | Bỏ vế | 2 |
| R24 | 48 | Đoạn độ nhọn dư (excess kurtosis) "trung vị từ −1,23 đến −1,13… gần −1,2 của phân bố đều. Dù vậy…" | Lạc đề, thống kê phụ | Rút còn ½ câu hoặc bỏ | 3 |
| R25 | 33, 40 | "giá trị 10⁻¹¹ được chọn chỉ vì đứng đầu lưới"; "uniform được chọn vì đứng trước trong lưới" | Chi tiết phá hòa (tie-break) | Giữ "var_smoothing không ảnh hưởng kết quả"; bỏ phần đứng đầu lưới | 2 |
| R26 | 49, 50, 51 | Mẫu ví dụ B → rice 1,0 nêu 3 lần (3.5.2, đoạn sau Hình 3.15, Bảng 3.20 dòng 1); quy tắc kiểm tra đầu vào lặp nguyên văn 2.2.3 | Lặp | 3.5.2: dẫn "cùng miền giá trị mục 2.2.3"; ví dụ chỉ trình bày một lần (kèm Hình 3.15). Thống nhất "rice"/"lúa" | 4–5 |
| R27 | 24, 27, 32 | Ba ghi chú mẫu số độ lệch chuẩn khác nhau: "mẫu số bằng số fold" (24), "mẫu số n − 1" (27), "mẫu số n" (32) | Chi tiết thư viện, gây rối | Giữ một chú thích ở 2.5.2 (hoặc chú thích bảng) | 2 |
| R28 | 15, 24, 52, 53 | Kết luận chương 1, 2, 3 và KẾT LUẬN: 3.6 và KẾT LUẬN lặp gần nguyên văn (0,98366 ± 0,00111; 0,99566 ± 0,00462; 430/440; p ≈ 0,008; 88%; test đã dùng) | Lặp số liệu | Kết luận chương 3–4 câu, không lặp số; KẾT LUẬN đoạn 1 (tóm quy trình, seed 42) rút còn 2 câu | 10–12 |
| R29 | ix | "Mức chồng lặp… mục 3.2.4; lịch sử sử dụng tập test… mục 3.3.2 và phần Kết luận"; đoạn 2 và 3 Mở đầu đều mô tả nội dung báo cáo | Mục lục bằng lời, lặp | Giữ đoạn cấu trúc 3 chương; bỏ câu dẫn mục | 3 |
| R30 | 16 | "T, H và R biểu diễn temperature… còn T ở số mũ là phép chuyển vị." | Tự tạo nhập nhằng rồi giải thích | Đổi ký hiệu (ví dụ t, h, r hoặc viết hàng ngang không chuyển vị) rồi bỏ câu | 1 |
| R31 | 35, 41, 44, 47 | "(hàng là nhãn thật, cột là nhãn dự đoán)", "Mỗi điểm… là F1 macro trung bình… thanh lỗi là độ lệch chuẩn", "(trục tung bắt đầu từ 0,90…)" ×2 | Giải thích cách đọc hình trong thân bài | Đưa vào nhãn trục/chú thích hình; bỏ khỏi lời văn | 4 |
| R32 | 22 | "Thực nghiệm dùng seed 42 và khảo sát độ sâu, kích thước lá. Cây và rừng dùng trực tiếp… Gaussian NB dùng chuỗi xử lý có StandardScaler." | Lặp Bảng 2.5 | Bỏ | 2 |
| R33 | 21 | Câu dẫn "Không gian khảo sát của KNN gồm 9 giá trị k, 3 khoảng cách, 2…, 3…, tổng cộng 162" | Lặp nội dung Bảng 2.4 | Rút: "Bảng 2.4 liệt kê không gian khảo sát (9 × 3 × 2 × 3 = 162 tổ hợp)." | 1 |
| R34 | 25 | "bộ A và bộ B là hai tệp dữ liệu cùng tải từ kho GitHub đã nêu ở mục 2.2.1 [10]. Cả hai bộ có bảy đặc trưng…"; Bảng 3.1 năm dòng đầu (tệp, ban đầu, trùng, sau loại trùng, số đặc trưng, số lớp) | Trùng Bảng 2.2 và Bảng 3.3 (con số 2.200/1.796/1.693/7/22/19 xuất hiện ở 3 bảng) | Bảng 3.1 chỉ giữ phần chia tập (train, test, fold, mẫu/lớp); Bảng 3.3 bỏ hai dòng trước/sau loại trùng; cột "Cách xử lý" bỏ các ô không phải xử lý ("Đếm trên tệp gốc") | ~12 |
| R35 | 28–29 + Hình 3.5 | Hình 3.5 (lượng mưa B) và lời "Trên B, pH tập trung quanh 6–7…" | B ≈ tập con của A (88%), phân bố gần như A | Cân nhắc bỏ Hình 3.5, giữ 1 câu so sánh B với A | ~12 |

### CÂN NHẮC (Chương 1 — lý thuyết dài so với phạm vi đề tài; cần cân đối với mục tiêu ~60 trang)

| # | Trang | Nội dung | Nhận xét | Đề xuất |
|---|---|---|---|---|
| C1 | 1–3 | Bán giám sát, tự giám sát, tăng cường + Hình 1.1, Hình 1.2 | Đề tài là phân loại có giám sát; DL report cũng có Bảng 1.1 tương tự nhưng ngắn | Giữ Bảng 1.1, bỏ Hình 1.1–1.2 và rút đoạn văn (~20 dòng) |
| C2 | 3, 6, 11 | Bảng 1.1, 1.2, 1.3 tóm tắt lại đúng đoạn văn ngay trước | Mỗi tiểu mục vừa viết vừa lập bảng cùng ý | Chọn một: giữ bảng, rút lời văn (hoặc ngược lại) |
| C3 | 4 | "Số mẫu và số đặc trưng là hai đại lượng khác nhau. Thêm một quan sát làm tăng số hàng…"; "hàng của X và phần tử tương ứng của y phải thay đổi cùng nhau" | Hiển nhiên | Bỏ (~5 dòng) |
| C4 | 4 | Đoạn tổng thể–mẫu (ví dụ khảo sát sinh viên một lớp) | Ý đúng nhưng đã nói lại ở 1.3.1 và 1.4.2 (đại diện) | Gộp 1 câu |
| C5 | 5–6 | Mô tả Hình 1.3 (Counts, Energy, máy 3, máy 4); "Hai biểu đồ sử dụng hai bộ dữ liệu khác nhau." | Đọc hình nguồn quá kỹ | Rút còn 1 câu |
| C6 | 9–10 | "Giá trị âm chỉ quan sát thấp hơn trung bình…"; cột hằng nêu 2 lần; ví dụ min–max + "Dữ liệu mới vẫn dùng hai cực trị 50 và 200 đã lưu…" (lặp ý câu trước) | Hiển nhiên/lặp | Rút ~6 dòng |
| C7 | 10 | One-hot: 2 đoạn, ví dụ A/B/C, "Nếu đảo cột A với B…" | Dữ liệu không có đầu vào phân loại | Rút còn 1–2 câu (~6 dòng) |
| C8 | 12–13 | Rủi ro thực nghiệm (1.3), ví dụ mất mát bình phương hồi quy | KNN không tối ưu hàm mất mát; "Trung bình cho phép xem sai số trên mỗi mẫu…" hiển nhiên | Rút |
| C9 | 14 | Mô tả trục Hình 1.9; chính quy hóa | Đọc hình; chính quy hóa không dùng | Rút ~4 dòng |
| C10 | 15 | Đoạn ví dụ "một lần chạy dùng phiên bản dữ liệu đã loại bản ghi trùng…" | Ví dụ minh họa dài | Rút 1 câu |
| C11 | iv–v | Hai bảng phân công (theo nhiệm vụ và theo thành viên) cùng nội dung | Mẫu khoa có thể yêu cầu; main cũng 2 trang | Giữ nếu mẫu bắt buộc, nếu không giữ bảng theo thành viên |
| C12 | vi | Từ viết tắt ít dùng: CSV, NIST, TP/FP/FN (chỉ 1 lần), DL | Thừa nhẹ | Bỏ mục dùng ≤1 lần |
| C13 | 38 | Bản ghi maize với đủ 7 giá trị | Có giá trị minh họa (mẫu chung A–B) | Giữ, có thể bỏ 7 số chi tiết |
| C14 | 39 | 3.4.1 dẫn số learning curve 25% (0,85795) làm bằng chứng, trong khi 3.4.5 thừa nhận điểm 25% do lấy mẫu không phân tầng | Lặp sớm + bằng chứng yếu | Dẫn tới 3.4.5, không lặp số |
| C15 | ix | "Các ví dụ và hình minh họa trong Chương 1 lấy từ tài liệu tham khảo…" | Rào đón; nguồn đã ghi ở từng hình | Có thể bỏ |

**Tổng tiết kiệm ước lượng:** Nên bỏ ~95–110 dòng (~2,5 trang, phần lớn nhờ bỏ Bảng 2.6, Hình 3.1, Hình 3.11, Bảng 3.18, Bảng 3.8, mục 3.1.2); Nên rút gọn ~130–150 dòng (~3–3,5 trang); Cân nhắc (Chương 1) ~60–80 dòng (~1,5–2 trang). Tổng ≈ 6–8 trang. Nếu cần giữ ~60 trang, nên dùng phần tiết kiệm cho các mục THIẾU ở (d).

Gốc rễ cấu trúc của nhiều lặp lại ở Chương 3: lưới 162 cấu hình đã chạy ở 3.3.1, nên "KNN tối ưu" ở 3.4 trùng KNN ở 3.3 → 3.4.2 và 3.4.6 nhắc lại số của 3.3. Đề xuất: 3.3 nói rõ "dòng KNN là cấu hình chọn từ 162 tổ hợp (chi tiết 3.4)"; 3.4.6 chỉ bổ sung kiểm định McNemar + thảo luận, không lập lại bảng.

## (c) Đề xuất Bảng 2.4 và Bảng 2.5

### Vấn đề hiện tại
- Bảng 2.4 cột "Tham số hoặc bước" trộn 2 loại: siêu tham số (k, khoảng cách, trọng số), bước tiền xử lý trong Pipeline (thang đo), thiết lập cố định (brute) và thông tin quy trình (số cấu hình, số fold, tiêu chí chọn, huấn luyện lại).
- Bốn dòng quy trình đã có ở 2.5.1 ("GridSearchCV… cùng năm fold… F1 macro trung bình cao nhất được huấn luyện lại trên toàn bộ tập train") → trùng.
- Câu dẫn trước bảng lặp lại 9/3/2/3/162.
- Không nguồn tham chiếu nào để số fold/tiêu chọn/refit trong bảng siêu tham số (main Bảng 3.2, 4.3; CEUR Table 5; DL Bảng 2.9 chỉ có thiết lập huấn luyện).

### Phương án đề xuất (ưu tiên)
**Bảng 2.4: Không gian siêu tham số của KNN**

| Siêu tham số (tên trong scikit-learn) | Giá trị khảo sát | Số giá trị |
|---|---|---|
| Số láng giềng k (n_neighbors) | 1, 3, 5, 7, 9, 11, 15, 21, 31 | 9 |
| Độ đo khoảng cách (p) | Manhattan (p = 1), Euclidean (p = 2), Minkowski p = 3 | 3 |
| Trọng số láng giềng (weights) | uniform, distance | 2 |
| Biến đổi thang đo (bước trong Pipeline) | Không biến đổi, StandardScaler, MinMaxScaler | 3 |
| **Tổng số tổ hợp** | 9 × 3 × 2 × 3 | **162** |

- Dòng "Cách tìm láng giềng: brute" → chuyển vào câu văn: "Các tham số khác giữ mặc định; thuật toán tìm láng giềng cố định là vét cạn (brute)." (hoặc để ở chú thích dưới bảng "Cố định: algorithm = brute").
- "Số fold = 5", "Tiêu chí = F1 macro trung bình", "Huấn luyện lại trên toàn bộ train" → bỏ khỏi bảng (đã có ở 2.5.1).
- Câu dẫn: "Bảng 2.4 liệt kê không gian khảo sát." — bỏ việc liệt kê lại số.
- Tùy chọn: thêm cột "Giá trị được chọn (A / B)" thì có thể bỏ Bảng 3.6 (nhưng bảng ở Ch.2 nên chỉ là thiết kế; giữ Bảng 3.6 ở Ch.3 là hợp lý hơn — main cũng tách Bảng 3.2/4.3).

### Bảng 2.5 — vấn đề
- Cột "Vai trò" (Mô hình cơ sở / Mô hình so sánh / Mô hình so sánh) lặp lời văn 2.4 và Bảng 2.1; hai trong ba ô giống nhau.
- Cột "Cấu hình khảo sát" trộn thiết lập cố định (StandardScaler, 200 cây) với lưới; giải thích tên tham số trong ngoặc lặp hai lần ("độ sâu tối đa", "số mẫu tối thiểu ở lá"); "None: không giới hạn" là giải thích ký hiệu.
- Thiếu: seed 42 RF (nằm ở lời văn), tiêu chí Gini (lời văn).

**Đề xuất Bảng 2.5: Thiết lập và lưới siêu tham số của các mô hình đối chiếu** (gộp được với KNN thành một bảng duy nhất nếu muốn giống main Bảng 3.2)

| Mô hình | Tiền xử lý / thiết lập cố định | Lưới siêu tham số | Số cấu hình |
|---|---|---|---|
| Gaussian NB (cơ sở) | StandardScaler | var_smoothing ∈ {10⁻¹¹, 10⁻⁹, 10⁻⁷} | 3 |
| Decision Tree | Gini; seed 42 | max_depth ∈ {5, 10, không giới hạn}; min_samples_leaf ∈ {1, 3} | 6 |
| Random Forest | 200 cây; Gini; seed 42 | max_depth ∈ {10, không giới hạn}; min_samples_leaf ∈ {1, 2} | 4 |

- Giải thích tên tham số tiếng Việt một lần ở lời văn 2.4 (max_depth = độ sâu tối đa…), không lặp trong ô.
- Vai trò "cơ sở" đặt trong ngoặc sau tên mô hình; bỏ cột Vai trò.
- Thêm ở Chương 3 bảng "Cấu hình được chọn của bốn mô hình (A/B)" — mở rộng Bảng 3.6 thành 4 mô hình (hiện chỉ có KNN; DT/RF chưa báo cáo giá trị được chọn).

## (d) Nội dung THIẾU so với báo cáo mẫu

1. **Tổng quan nghiên cứu liên quan + bảng đối chiếu kết quả**: chỉ dẫn [9] Prity (tr.16, 47). n01 có Bảng 1.6 "Kết quả của một số công trình"; khảo sát cùng bộ Kaggle có CEUR (Mancer et al.: KNN test 97,72%, NB 99,31%, RF 99,09% trước tinh chỉnh), Atlantis, AgroXAI, Farmer's Assistant. Kết quả KNN A của nhóm (97,73%) gần như trùng CEUR → nên có bảng đối chiếu ~6 dòng ở Ch.1 hoặc 3.4.6.
2. **Phần cứng thực nghiệm** (CPU, RAM, hệ điều hành): báo cáo đưa thời gian (Bảng 3.17, RF 407 ms) nhưng không nêu máy. n01 Bảng 3.1 có. Đề xuất đổi 3.1.3 thành bảng môi trường 5 dòng.
3. **Phương pháp kiểm định thống kê** (McNemar, η², độ nhọn) xuất hiện lần đầu ở kết quả (tr.47–48), chưa có ở 2.5.2.
4. **Cấu hình được chọn của Gaussian NB, Decision Tree, Random Forest** (chỉ có var_smoothing trong lời văn).
5. **Chỉ số theo lớp** (precision/recall/F1 từng lớp, ít nhất cho các lớp có lỗi) — Bảng 2.1 hứa "chỉ số từng lớp", DL Bảng 3.4 có; báo cáo chỉ nêu F1 jackfruit.
6. **Kiến trúc giải pháp/ứng dụng** (mẫu H02 Ch.2 yêu cầu "kiến trúc giải pháp"): chưa có sơ đồ app.py – demo_core.py – gói joblib – người dùng; Hình 2.2 chỉ là quy trình thực nghiệm.
7. (Nhẹ) Trích đoạn mã chính (Pipeline + GridSearchCV) — n01 §3.2 "Lập trình" có; tùy yêu cầu giảng viên.
