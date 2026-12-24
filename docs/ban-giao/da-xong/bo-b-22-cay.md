# Đổi bộ B từ 18 sang 22 cây (lần chạy 10)

- **Cập nhật:** 23/12/2026 (Claude Code). **AI giữ:** không.
- **Trạng thái: ĐÓNG.** Người dùng chốt giữ B 18 cây (23/12/2026). Lần 10 chỉ để tham khảo, không đưa số vào báo cáo.

## Yêu cầu khi thử
- B có 22 cây: 18 cây chung với A và 4 cây rút ngẫu nhiên bằng seed 42 trong 21 cây còn lại của Karnataka: arecanut, bajra, sesame, sunflower. Tổng 12.140 mẫu.
- Chạy xong thì báo kết quả; duyệt rồi mới sửa demo, báo cáo.

## Kết quả lần 10 (F1 macro, %)
| Mô hình | B: kiểm định chéo | B: test | B lần 09: test |
|---|---|---|---|
| KNN | 77,46 ± 0,78 | 77,98 (1.915/2.428) | 80,67 |
| Gaussian NB | 75,28 ± 0,66 | 76,10 | 77,08 |
| Decision Tree | 86,04 ± 0,39 | 85,80 | 87,20 |
| Random Forest | 88,31 ± 1,02 | 86,87 | 89,33 |

- Bộ A và cấu hình KNN (k = 15, Manhattan, MinMaxScaler) không đổi.
- Điểm khác lần 09: cấu hình điểm cao nhất là k = 9 (trước là k = 5); ngưỡng 0,05 điểm chọn k = 11, ngưỡng 0,10–0,50 chọn k = 15 (trước là 0,05–0,50); cặp lớp chồng lấn 29/231 (trước 22/153); chia theo huyện KNN còn 71,69%.
- arecanut chồng lấn với banana, coconut, coffee, papaya và là cây khó mới (F1 58,3%).

## Đã kiểm
Script độc lập `backups/lan_10_22cay/kiem.py` tính lại bốn chỉ số ở train, kiểm định, test của cả bốn mô hình: khớp ở cả A và B.

## Tệp
`crop_ml_crop_a_10.zip`, `crop_ml_crop_b_10.zip` ở gốc repo (hai thư mục `outputs/crop_*_10` đã dọn ngày 24/12/2026); notebook đã chạy `backups/lan_10_22cay/chay_a.ipynb`, `chay_b.ipynb`; bản sao lưu notebook, demo, báo cáo 18 cây ở cùng thư mục.
