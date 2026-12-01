# Phản biện chuyên môn – Báo cáo nhóm 08 (nhom08m.pdf)

Người soạn: ủy viên phản biện (vai giả lập). Số trang = trang in ở chân trang. Đã đối chiếu số liệu với `outputs/crop_a_02/comparison.csv`, `knn_learning_curve.csv`, `knn_ablation.csv` và mã notebook (không chạy lại).

## 1. Nhận xét

### (a) Điểm mạnh về phương pháp
- Kiểm soát rò rỉ đúng chuẩn: loại trùng trước khi chia; EDA, IQR, MI tính trên train (tr. 16–17, 26–27); scaler và SelectKBest(MI) nằm trong Pipeline nên fit lại từng fold (tr. 17, 37).
- Mọi mô hình dùng chung 5 fold StratifiedGroupKFold (notebook: `shuffle=True, random_state=42`), chọn theo F1 macro, chỉ xem test sau khi chốt (tr. 17, 20).
- Ablation 2×2 (cấu hình × chọn đặc trưng) rõ ràng, có Bảng 3.15–3.16 (tr. 37–38); learning curve, so sánh brute/KD/Ball-Tree (tr. 39–40).
- Trung thực khoa học hiếm thấy: tự nêu KNN thua GNB, có McNemar (8/0, p≈0,008; RF 9/2, p≈0,065 – đã tự tính lại, đúng), tự nêu tập test đã xem, lạc quan do chọn trên cùng fold, B không độc lập (88% trùng) (tr. 27, 29, 38, 41, 47).
- Phát hiện B gần như tập con của A với 5 cặp nhãn đổi tên (tr. 27) – một phát hiện dữ liệu có giá trị.

### (b) Điểm yếu / lỗ hổng còn lại
| Vấn đề | Mức | Đã thừa nhận? |
|---|---|---|
| Tập test A/B đã xem trong các lần phát triển trước | Trung bình | Có (tr. 29, 46, 47); chưa có test mới |
| Điều chỉnh-7 chọn trên cùng 5 fold dùng để đo mức tăng (+1,33/+3,82 điểm) | Trung bình | Có (tr. 38, 41); chưa làm nested CV |
| A và B không phải hai bằng chứng độc lập | Trung bình | Có (tr. 27, 47) |
| Một seed, một cách chia; nhiều cấu hình B chênh < 0,002 (17 cấu hình) → thứ hạng cấu hình gần như nhiễu | Nhẹ–TB | Có một phần (tr. 36, 47) |
| Lưới đối chứng lệch: KNN 162 cấu hình, GNB 3, DT 6, RF 4 | Nhẹ (thực ra làm kết luận "GNB thắng" mạnh hơn) | Có (tr. 28) |
| GNB đặt sau StandardScaler: thừa (GNB bất biến với biến đổi affine từng đặc trưng; chỉ ảnh hưởng qua var_smoothing tính theo phương sai lớn nhất) | Nhẹ | Chưa giải thích |
| Không nêu khả năng dữ liệu Kaggle là dữ liệu sinh/tăng cường (độ nhọn dư trong lớp ≈ −1,2 như phân bố đều, η² của K = 0,996) | Trung bình về diễn giải | Một phần ("độ tách lớp rất cao", tr. 42) |
| Cảnh báo ngoài miền chỉ theo min–max từng đặc trưng, không phát hiện tổ hợp bất thường | Nhẹ | Chưa |
| Chọn KNN dù thua GNB | Lựa chọn hợp lý theo đề tài, không phải lỗi | Có, lập luận rõ (tr. 42) |
| So sánh với Prity/Mancer chỉ tương đối | Lựa chọn hợp lý | Có (tr. 30) |

### (c) Lập luận chưa chặt / vượt bằng chứng
1. **Tr. 36**: "Khi giữ thang gốc hoặc dùng MinMaxScaler, pH với miền giá trị hẹp đóng góp ít hơn." Sau MinMax mọi đặc trưng cùng miền [0,1], nên "miền hẹp" không còn là lý do. Đề xuất: "Với MinMaxScaler, pH tập trung ở một phần nhỏ của miền [0,1] (SD/miền nhỏ hơn K và rainfall), nên đóng góp vào khoảng cách ít hơn so với sau z-score."
2. **Tr. 42**: "|r| trung bình 0,085, phù hợp với giả định độc lập có điều kiện" – tương quan Pearson gần 0 chỉ là không phụ thuộc tuyến tính. Đề xuất: "…cho thấy hầu như không có phụ thuộc tuyến tính trong từng lớp, phù hợp một phần với giả định độc lập có điều kiện."
3. **Tr. 42**: nên thêm: "Phân bố trong lớp gần dạng đều gợi ý dữ liệu có thể đã được sinh hoặc tăng cường, nên độ tách lớp cao có thể không phản ánh dữ liệu thực địa."
4. **Tr. 47 (Kết luận)**: "KNN được dùng cho chương trình minh họa vì giải thích được qua láng giềng" – lý do chính ở tr. 42 là định hướng đề tài. Đề xuất: "…theo định hướng đề tài và vì dự đoán giải thích được qua láng giềng; nếu chỉ xét độ chính xác, Gaussian NB phù hợp hơn."
5. **Tr. 42**: "KNN tối ưu có độ lệch chuẩn CV thấp nhất trên A" (0,00111) – đúng số liệu, nhưng với 5 fold và một seed, SD này bản thân có sai số lớn; nên thêm "trong lần chạy này".

## 2. Câu hỏi vấn đáp (cơ bản → khó)

**Q1. Trình bày nguyên lý KNN. Vì sao gọi là "lazy learner"? Fit và predict tốn chi phí ở đâu?**
Gợi ý: lưu tập train; khi dự đoán tính khoảng cách đến mọi mẫu, lấy k gần nhất, bỏ phiếu (đồng đều hoặc nghịch đảo khoảng cách) (tr. 17–18). Fit gần như chỉ lưu dữ liệu (~1–2 ms), chi phí ở truy vấn O(n·d) với brute (Bảng 3.18, tr. 40).

**Q2. k nhỏ và k lớn ảnh hưởng thế nào? Nhóm chọn k ra sao, và vì sao k = 31 tụt mạnh trên B?**
Gợi ý: k nhỏ nhạy nhiễu (phương sai cao), k lớn làm mờ ranh giới (thiên lệch cao). k chọn bằng GridSearchCV 5 fold theo F1 macro (Bảng 2.4). B: k = 31 còn 0,95629 vì lớp nhỏ chỉ ~19–20 mẫu train, lân cận 31 điểm chứa nhiều mẫu lớp khác (tr. 36).

**Q3. Vì sao phải chuẩn hóa với KNN? Tại sao trên A cấu hình tốt nhất lại là giữ thang gốc, và StandardScaler lại kém nhất?**
Gợi ý: khoảng cách cộng trực tiếp các chênh lệch nên đặc trưng thang lớn chi phối. Thang gốc ngầm cho K, rainfall, humidity, P (MI cao) trọng số lớn và pH (MI thấp nhất 0,709) trọng số nhỏ – vô tình là "trọng số đặc trưng" tốt. StandardScaler cân bằng pH/temperature ngang K/rainfall → làm loãng khoảng cách (Bảng 3.13: A 0,97785; B 0,99013, tr. 35–36).

**Q4. Manhattan, Euclidean, Minkowski p = 3 khác nhau thế nào? Trọng số distance có nhược điểm gì khi đánh giá trên train?**
Gợi ý: công thức (2.4), p càng lớn càng nhấn chênh lệch lớn nhất. Với distance, mẫu train là láng giềng của chính nó ở khoảng cách 0 → F1 train = 1, không nói lên tổng quát hóa (tr. 28). Chênh distance/uniform chỉ 0,00062 < SD (tr. 36).

**Q5. Vì sao chọn cấu hình bằng F1 macro thay vì Accuracy?**
Gợi ý: F1 macro cho mỗi lớp trọng số ngang nhau; B lệch lớp (24–139). Ví dụ Ban đầu-7 trên B: Accuracy CV 0,98080 nhưng F1 macro 0,95742 ± 0,02636 (tr. 34); DT B: Accuracy test 98,53% nhưng F1 0,94745 do jackfruit (recall 0,20) (tr. 29, 32).

**Q6. Nhóm làm gì để tránh rò rỉ dữ liệu? Nếu fit StandardScaler trên toàn bộ dữ liệu trước khi chia thì sai ở đâu?**
Gợi ý: loại trùng trước chia; EDA/IQR/MI trên train; scaler và SelectKBest trong Pipeline fit theo fold; test chỉ dùng sau khi chốt (tr. 16–17, 37). Fit trên toàn bộ làm thông tin phân bố của test/fold kiểm định lọt vào bước tiền xử lý → điểm lạc quan.

**Q7. Vì sao dùng StratifiedGroupKFold, nhóm (group) ở đây là gì, và nó có thực sự khác StratifiedKFold không?**
Gợi ý: nhóm = các bản ghi có cùng 7 đầu vào sau làm tròn 6 chữ số; đảm bảo bản sao/gần trùng không nằm cả train lẫn kiểm định. Sau loại trùng mỗi nhóm chỉ còn một dòng nên kết quả tương đương phân tầng theo dòng; giữ lại để phòng dữ liệu lặp (tr. 16–17). Trả lời thẳng thắn là "trên dữ liệu này không khác".

**Q8. Vì sao Gaussian NB – mô hình đơn giản nhất – lại tốt nhất trên test A? Dữ liệu có thỏa giả định Gaussian không?**
Gợi ý: (1) trong lớp gần như không tương quan (|r| TB 0,085); (2) NB học phương sai riêng từng đặc trưng từng lớp, KNN dùng một metric chung → khó tách vùng chồng lấn rice–jute; (3) một phần lỗi là mẫu khó (tr. 42). Không thỏa Gaussian (excess kurtosis ≈ −1,2, gần phân bố đều), nhưng với η² rất cao (K 0,996) chỉ cần trung bình/phương sai theo lớp là tách được. Nên thừa nhận: dữ liệu có thể đã được sinh.

**Q9. Đặt StandardScaler trước GaussianNB có cần không?**
Gợi ý: không cần về nguyên tắc – GNB ước lượng trung bình/phương sai từng đặc trưng nên bất biến với biến đổi tuyến tính từng cột; ảnh hưởng duy nhất là var_smoothing (cộng ε = var_smoothing × phương sai lớn nhất). Ba giá trị var_smoothing cho cùng điểm (tr. 28) → không đổi kết luận. Giữ để thống nhất Pipeline.

**Q10. Kiểm định McNemar dùng để làm gì, tính thế nào ở đây? Vì sao không dùng t-test trên 5 fold?**
Gợi ý: so sánh hai bộ phân loại trên cùng tập test, chỉ xét mẫu bất đồng b, c; dạng chính xác nhị thức khi b + c nhỏ. KNN vs GNB: b = 0, c = 8 → p = 2·0,5⁸ ≈ 0,008; KNN vs RF: 9/2 → p ≈ 0,065 (tr. 41). t-test ghép cặp trên fold vi phạm độc lập (các fold chung dữ liệu train) → phương sai bị đánh giá thấp; nhóm chỉ xem so sánh fold là mô tả.

**Q11. η² là gì và nó nói gì về độ khó của bài toán?**
Gợi ý: η² = SS giữa lớp / SS toàn phần của một đặc trưng (ANOVA một nhân tố), ∈ [0,1]. K 0,996, humidity 0,968, P 0,947 trên train A (tr. 42) → riêng từng biến đã gần như tách lớp, giải thích điểm 97–100% và vì sao không suy ra hiệu quả thực địa.

**Q12. Learning curve của B cho kết luận gì? Có phải quá khớp hay dưới khớp?**
Gợi ý: ở 270 mẫu cả train (0,878) và kiểm định (0,858) đều thấp → thiếu dữ liệu/thiên lệch cao ở lớp nhỏ, không phải quá khớp; ở 1.083 mẫu hai đường gần trùng (chênh ~0,0004), kiểm định còn tăng nhẹ (Bảng 3.17, tr. 39). Lưu ý điểm 25% bị ảnh hưởng do lấy mẫu con ngẫu nhiên không phân tầng (một fold thiếu một lớp).

**Q13. Mức tăng +3,82 điểm trên B nhờ "tối ưu cấu hình" có đáng tin không? Làm sao đo không lạc quan?**
Gợi ý: không hoàn toàn – Ban đầu-7 là một điểm trong lưới và Điều chỉnh-7 là max trên cùng 5 fold nên mức tăng không thể âm và lạc quan; trên B thực chất chỉ đổi StandardScaler → MinMaxScaler (tr. 38). Cách chặt: nested CV (vòng ngoài đánh giá, vòng trong chọn cấu hình), lặp nhiều seed. Đã ghi ở hướng phát triển (tr. 47).

**Q14. Chọn đặc trưng bằng MI giúp gì và vì sao mô hình cuối vẫn giữ 7 đặc trưng?**
Gợi ý: MI đo phụ thuộc kể cả phi tuyến; temperature, pH thấp nhất (Bảng 3.14). Với cấu hình ban đầu trên B tăng +3,62 điểm (vì StandardScaler khuếch đại pH/temperature), nhưng với cấu hình tối ưu giảm −0,58 (A), −0,22 (B) và tăng thời gian fit (0,003 → 0,07–0,11 s) (Bảng 3.16, tr. 38–39). Hạn chế: Điều chỉnh-5 không tinh chỉnh lại siêu tham số.

**Q15. KNN thua GNB có ý nghĩa thống kê, sao vẫn chọn KNN? Điểm top-3 trong demo có phải xác suất không?**
Gợi ý: đề tài nghiên cứu KNN; KNN giải thích qua láng giềng cụ thể (bảng láng giềng trong app), truy vấn vài ms; báo cáo đã nói rõ nếu chỉ ưu tiên độ chính xác thì GNB hợp hơn (tr. 42). Điểm top-3 là tỷ lệ phiếu có trọng số của k láng giềng, với k = 5 uniform chỉ nhận 0; 0,2; …; 1 – không phải xác suất đã hiệu chỉnh, càng không phải xác suất canh tác thành công; chỉ hiển thị nhãn có phiếu (tr. 43–44). Hiệu chỉnh cần CalibratedClassifierCV.

**(Câu dự phòng) Tập test đã được "xem" trong quá trình phát triển nghĩa là gì, ảnh hưởng thế nào?**
Gợi ý: các quyết định thiết kế (lưới, cách xử lý nhãn groundnut, biến thể ablation) có thể đã bị ảnh hưởng gián tiếp bởi điểm test → test không còn hoàn toàn "chưa thấy", có thể lạc quan. Cấu hình vẫn chọn tự động bằng CV nên tác động hạn chế; cách khắc phục là một tập test mới (dữ liệu thực địa) (tr. 29, 47).

## 3. Đánh giá tổng thể của phản biện
- **Đạt**, mức **Giỏi** (cận xuất sắc về phương pháp đánh giá; điểm trừ chủ yếu ở đóng góp mô hình: KNN không vượt baseline, dữ liệu dễ và có thể là dữ liệu sinh, B không độc lập).
- 3 việc nên làm thêm (không bắt buộc):
  1. Nested CV (hoặc lặp 5×5 CV với nhiều seed) cho KNN và GNB để có ước lượng không lạc quan và khoảng tin cậy.
  2. Thử KNN có trọng số đặc trưng (nhân theo MI hoặc học metric như NCA) – trực tiếp nhắm vào giải thích "metric chung" khiến KNN thua GNB ở rice–jute.
  3. Sửa 4–5 câu ở mục (c) (tr. 36, 42, 47) và thêm một câu về khả năng dữ liệu Kaggle là dữ liệu sinh.
