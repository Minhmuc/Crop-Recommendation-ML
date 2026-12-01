# Ghi chú nguồn số liệu – viet2 (Chương 3)

Mọi số trong ops.json do `build_ops.py` (cùng thư mục) đọc trực tiếp từ CSV và định dạng, kèm assert. Chạy lại: `D:/Crop-Recommendation-ML/.venv/Scripts/python.exe build_ops.py`. Không fit mô hình; chỉ nạp `DecisionTree_search.joblib` của B để đọc cây đã lưu (decision_path, get_depth).
Viết tắt: A = `outputs/crop_a_02/`, B = `outputs/crop_b_02/`.

## Kiểm neo (bao_cao.txt sau khi gộp khoảng trắng)
Mọi `anchor`/`old` xuất hiện đúng 1 lần. `caption_startswith` "Hình 3.5:" và "Hình 3.9:" xuất hiện 2 lần: một ở danh mục hình (đầu báo cáo), một ở tên hình trong thân bài. Script áp cần chọn tên hình trong thân bài.

## P6 – lưới và fold (cuối phần lời văn của 3.3.1, sau đoạn "Cột F1 macro tập train…")
- Bảng luoi_doi_chung: `{DecisionTree,RandomForest,GaussianNB}_cv_raw.csv` của A, B; cột `params`, `mean_test_f1_macro`, `std_test_f1_macro`. Dấu * = `comparison.csv` cột `best_params`.
- Điểm train ở độ sâu 5 (0,31514; 0,61102): `DecisionTree_cv_raw.csv` cột `mean_train_f1_macro`.
- Giảm 0,5–1,2 điểm khi 1→3 mẫu/lá: hiệu `mean_test_f1_macro` (A: 0,91 và 0,51; B: 1,19 và 1,19).
- "chênh nhau không quá 1,4 điểm": khoảng của 4 cấu hình DT khác độ sâu 5 (A 0,98748−0,97343).
- RF chênh 0,00003 (A) / 0,00149 (B): max−min `mean_test_f1_macro` của `RandomForest_cv_raw.csv`.
- Cây B sâu 8 tầng: `B/DecisionTree_search.joblib` → `best_estimator_.get_depth()`.
- Bảng fold_chon: cột `split0..4_test_f1_macro` của dòng cấu hình được chọn (KNN: `rank_test_f1_macro` = 1 trong `KNN_cv_raw.csv`); assert trung bình = `comparison.csv` `cv_f1_macro`. RF A dòng (10, 1).
- 0,00382 = `comparison.csv` cv_f1_macro DT − KNN (A).
- Đã đổi đoạn cũ: bỏ câu var_smoothing và câu 0,312/0,606 khỏi đoạn "Cột F1 macro…" (chuyển xuống lời bình mới, số đủ 5 chữ số); DT B độ sâu 5 = 0,60593 (CSV 0,605935).

## P7 – Hình features_by_crop (thay Hình 3.5, op replace_fig)
- Nguồn: `A/dataset_used.csv` lọc bằng `A/split.json` → `train_sample_ids` (1.760 dòng; sample_id = chỉ số dòng, khớp `test_predictions.csv`).
- Trung vị P apple 137, grapes 133; khoảng P 120–145; lượng mưa apple 100,1–125,0, grapes 65,0–74,8; độ ẩm chickpea 14,3–20,0, kidneybeans 18,1–25,0, lớp kế tiếp pigeonpeas 31,0; rice/jute: N 60–100, P 35–60, K 35–45, độ ẩm 80,2–84,9 / 70,9–89,9, lượng mưa 182,6–298,6 / 150,2–199,8.
- Bốn mẫu rice→jute (KNN): `A/test_predictions.csv`, `true_label`=rice, `pred_KNN`=jute, cột `rainfall` 186,8–200,9.
- Lý do dùng replace_fig thay vì chèn hình mới: tệp kiểm chứng 01/12 yêu cầu "thay thế, không thêm hình mới"; khung K của hình mới giữ nội dung Hình 3.5 nên hai đoạn cũ sau hình vẫn đúng.

## P5 – theo lớp (3.3.3, sau đoạn "Theo Bảng 3.10…")
- `{KNN,GaussianNB,DecisionTree,RandomForest}_classification_report.csv` (A, B): cột `precision`, `recall`, `f1-score`, `support`. Danh sách lớp được assert = mọi lớp có F1 < 1 ở ≥1 mô hình (A 9 lớp, có cotton, kidneybeans; B 4 lớp).
- Cặp nhầm (cotton←maize, kidneybeans/blackgram←pigeonpeas, DT A 6/9 trong nhóm blackgram–lentil–mothbeans): đếm `true_label` vs `pred_*` trong `test_predictions.csv`.
- KNN ở 3.3 là KNN tối ưu (`KNN_classification_report.csv` trùng `KNN_final_…`).

## LC A|B (replace_fig Hình 3.9 + lời bình)
- `A/knn_learning_curve.csv`, `B/knn_learning_curve.csv`: `so_mau`, `train`, `validation`, `validation_sd`. Mức tăng 1,65/0,79/0,29 = hiệu `validation`×100. SD A 0,00487→0,01351→0,00789→0,00111 (viết "không giảm đều"). SD B 0,05272→0,00462 giảm đơn điệu (assert).
- Thay câu A cũ (0,044→0,016) bằng câu về SD của B, rồi chèn đoạn A riêng sau đoạn B.

## P8 – Thảo luận
- Mức sàn: `test_predictions.csv` cột `true_label`; sklearn `accuracy_score`, `f1_score(average='macro')` với dự đoán hằng. A: 22 lớp × 20 mẫu, 4,55%, 0,00395; B: 19 lớp, rice 28/339, 8,26%, 0,00803.
- 1,83 điểm, 8 mẫu: `A/comparison.csv` test_f1_macro GNB − KNN; test_accuracy×440 (438 − 430).
- DT B: số mẫu train `B/dataset_used.csv` + `B/split.json`; ngưỡng 79,50 và nút chỉ chứa 19 arecanut + 19 jackfruit: `B/DecisionTree_search.joblib` (tree_.threshold, tree_.value). Độ ẩm/N của 4 mẫu sai và RF đúng 5/5: `B/test_predictions.csv` (`pred_DecisionTree`, `pred_RandomForest`).
- Không lặp ý 3.4.6 (NB ≥ KNN, đánh đổi), không dùng lập luận "gần chuẩn".

## P10 – Hạn chế
- Nội dung chuyển từ đoạn hạn chế ở KẾT LUẬN (đã rút còn 1 câu dẫn {S:han_che}); 4 lớp B có 5 mẫu test: `B/test_predictions.csv`. 1,33/3,82: số đã có trong báo cáo (Bảng 3.16).
- 3.6 Kết luận chương: thay câu cuối, thêm mức sàn và dẫn {S:han_che}.
