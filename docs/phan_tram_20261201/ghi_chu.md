# Ghi chú đổi lời văn sang phần trăm (01/12/2026)

`sua_loi_van.json` có 60 mục, thuộc 24 đoạn (id 7–21, 27, 28, 30, 31, 33, 34, 38, 39, 41). Máy đã kiểm: mỗi `goc` xuất hiện đúng 1 lần trong `van_ban`, các `goc` trong cùng đoạn không chồng nhau. Mọi số mới tính lại từ CSV gốc (`crop_a_02`, `crop_b_02`), không lấy từ số 5 chữ số đã làm tròn trong bài.

Lưu ý kỹ thuật: ở id 17 và 41, dấu ± trong Word có NBSP (U+00A0) hai bên; `goc` và `moi` giữ nguyên NBSP này.

## Giữ nguyên (không phải chỉ số phân loại hoặc đã đúng dạng)
- id 0: Entropy 0,971; Gini 0,48 / 0,955; log₂22 ≈ 4,46 (độ vẩn đục).
- id 1, 35, 37, 41: p ≈ 0,008; p ≈ 0,065; mức ý nghĩa 0,05; xác suất 0,5.
- id 2: khoảng humidity [0,100], pH [0,14].
- id 3, 5, 39: độ ẩm, lượng mưa, N/P/K (giá trị đặc trưng); "khe 1 điểm phần trăm độ ẩm" (đơn vị độ ẩm).
- id 4, 36: Pearson 0,736/0,803; |r| trung bình 0,085; kurtosis −1,23…−1,13.
- id 6: 9,09%, 11,82% (tỷ lệ giá trị gắn cờ, đã là %).
- id 22: mutual information 1,002 và 0,996 (nat).
- id 29, 32, 37: thời gian (giây, ms).
- id 37: η² 0,996 / 0,968 / 0,947; "điểm test 97–100%".
- id 8: "0,5–1,2 điểm phần trăm" (đối chiếu CSV: 0,51; 0,91; 1,20 — đúng).
- id 9: "khoảng 1,4 điểm phần trăm" giữ.
- id 23–26, 40: đã là điểm phần trăm (+1,33; −0,52; −0,58; −0,22) — đúng với knn_ablation.csv.
- id 27, 28, 35, 38: các mức 1,33; 3,82; 3,62; 0,58; 0,22; 1,01; 1,83; 0,37 điểm phần trăm đều khớp CSV, không đổi.
- id 38: Accuracy 4,55% và 8,26% đã là %.

## Viết lại ý vì làm tròn / đổi đơn vị
- id 9: "0,00003 trên A" → "dưới 0,01 điểm phần trăm trên A" (CSV: 0,994276 − 0,994248 = 0,000028); B 0,00149 → 0,15 điểm phần trăm.
- id 11: "thấp hơn điểm train 0,016 và 0,023" → 1,63 và 2,29 điểm phần trăm (tính chính xác từ CSV).
- id 20: "không quá 0,002" → "không quá 0,2 điểm phần trăm" (đếm lại: 17 cấu hình, khớp).
- id 31: "khoảng 0,0004" → "khoảng 0,04 điểm phần trăm" (0,99604 − 0,99566 = 0,000384).
- id 33: "0,0065" → 0,65 điểm phần trăm; sai số chuẩn Accuracy "0,007" → "0,7 điểm phần trăm" (√(0,9773·0,0227/440) = 0,0071) để cùng đơn vị với mức chênh; "0,0019" → 0,19 điểm phần trăm.
- id 30: "A đạt 0,956 … mức 0,858 của B" → 95,63% và 85,80% (ghi đủ 2 chữ số theo quy ước).
- id 10: "khoảng 0,988–0,989" → "khoảng 98,83–98,87%" (min fold GNB 0,98829, RF 0,98865); "dưới 0,975" → "dưới 97,5%" (ngưỡng, không phải số đo).
- id 13: chú thích Bảng 3.13: "Ô ghi 1,00000" → "Ô ghi 100,00" (khớp bang_pt.py), "bằng 1" → "bằng 100%".
- Mọi "bằng 1"/"đạt 1"/"ở 1" chỉ F1 → "100%"; "1,00000" trong lời văn → "100%".
- id 38: F1 macro mức sàn 0,00395 → 0,40%; 0,00803 → 0,80% (tính lại: A 0,003953; B 0,008031 với 19 lớp).
- id 34: trục tung "từ 0,90" → "từ 90%" — điều phối viên cần xác nhận Hình 3.10 vẽ lại bắt đầu đúng 90.

## Lệch giữa bảng (đổi bằng script) và CSV
- Độ lệch chuẩn F1 kiểm định chéo của Decision Tree trên B: CSV = 0,0116468 → **1,16%**. Script `bang_pt.py` nhân số đã làm tròn "0,01165" × 100 = 1,165 → in ra **1,17**. Lời văn dùng 1,16% (đúng CSV). Đề nghị sửa ô bảng (Bảng 3.5, và bảng nào khác có 0,01165) thành 1,16 cho thống nhất.
- Các số biên khác (0,94745; 0,98075; 0,85795; 0,00395) script làm tròn ra cùng kết quả với CSV, không lệch.
- Không phát hiện số nào trong 42 mục lệch với CSV ở mức 5 chữ số.
