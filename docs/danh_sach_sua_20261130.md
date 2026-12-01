# Danh sách phần đã sửa trong nhom08m.docx — 30/11/2026

Số trang là số in ở chân trang (phần chính). Bản trước khi sửa: `backups/nhom08m_truoc_tenoibo_17.docx`.

## 1. Thêm mới

| Nội dung | Vị trí |
|---|---|
| Hình 2.2: Quy trình thực nghiệm tổng thể (sơ đồ vẽ bằng script) + câu dẫn ở 2.5.1 | tr. 23 |
| Câu dẫn Bảng 2.4 ở 2.3.3 ("Không gian khảo sát của KNN gồm … 162 cấu hình…") | tr. 21 |
| Bảng 3.10: Tên gọi các biến thể KNN trong mục 3.4 (các bảng sau đánh số lại +1, cả danh mục) | tr. 38 |
| Bảng PL.1: Các tệp chính trong kho mã nguồn và vai trò (Phụ lục) | tr. 55 |
| Hình 3.12 vẽ lại (nhãn Ban đầu-7…), Hình 3.13 vẽ lại (nhãn tiếng Việt) từ CSV đã lưu | tr. 44, 45 |
| Danh mục hình/bảng: thêm Hình 2.2, Bảng 3.10; tên Hình 3.13 đổi theo | tr. vi–vii |

## 2. Sửa câu chữ (người viết Opus soạn, điều phối duyệt)

| # | Trang | Cũ | Mới |
|---|---|---|---|
| 1 | 17 | Đối chiếu SHA-256 ngày 08/11/2026 xác nhận cả hai CSV trong dự án | Đối chiếu mã băm SHA-256 ngày 08/11/2026 xác nhận cả hai tệp dữ liệu của nhóm |
| 2 | 17 | có metadata phiên bản 1 | có siêu dữ liệu ghi phiên bản 1 |
| 3 | 17 | data/crop_data1.csv | crop_data1.csv |
| 4 | 17 | data/crop_data2.csv | crop_data2.csv |
| 5 | sửa tiếp, xem mục 3 | Trong tập train, StratifiedGroupKFold tạo năm fold | Trong tập train, cách chia phân tầng theo nhóm (StratifiedGroupKFold) tạo năm fold |
| 6 | 19 | Mã kiểm tra rằng tập train và tập test | Một bước kiểm tra tự động xác nhận tập train và tập test |
| 7 | 19 | nằm trong Pipeline nên | nằm trong chuỗi xử lý (Pipeline) nên |
| 8 | 19 | sau khi chốt cấu hình trong lần chạy [4]. | sau khi chốt cấu hình [4]. |
| 9 | 21 | Hàm predict_proba cung cấp các điểm theo lớp | Hàm dự đoán xác suất của thư viện (predict_proba) trả về các điểm theo lớp |
| 10 | 21 | brute | Vét cạn (brute) |
| 11 | 1 | n_jobs=1 | 1 |
| 12 | 21 | Phương pháp brute duyệt trực tiếp tập train. | Cách tìm vét cạn (brute) duyệt trực tiếp toàn bộ tập train. |
| 13 | 21 | dùng brute để thống nhất | dùng cách vét cạn để thống nhất |
| 14 | 22 | Tham số var_smoothing giúp | Tham số làm trơn phương sai (var_smoothing) giúp |
| 15 | 22 | seed 42, n_jobs=1 và khảo sát | seed 42 và khảo sát |
| 16 | 22 | Gaussian NB dùng Pipeline với StandardScaler | Gaussian NB dùng chuỗi xử lý có StandardScaler |
| 17 | 22 | var_smoothing | var_smoothing (làm trơn phương sai) |
| 18 | 22 | max_depth | max_depth (độ sâu tối đa; None: không giới hạn) |
| 19 | 22 | min_samples_leaf | min_samples_leaf (số mẫu tối thiểu ở lá) |
| 20 | 22 | max_depth | max_depth (độ sâu tối đa) |
| 21 | 22 | min_samples_leaf | min_samples_leaf (số mẫu tối thiểu ở lá) |
| 22 | 22 | GridSearchCV khảo sát các cấu hình | Tìm kiếm lưới kết hợp kiểm định chéo (GridSearchCV) khảo sát các cấu hình |
| 23 | 23 | Hồ sơ từng bộ lưu cấu hình, seed, phiên bản thư viện và kết quả để đối chiếu. | Với từng bộ, cấu hình, seed, phiên bản thư viện và kết quả được lưu lại để đối chiếu (mục 3.1.3). |
| 24 | 24 | với quy ước ddof=0 của GridSearchCV [4]. | trong đó độ lệch chuẩn chia cho số fold, theo quy ước của tìm kiếm lưới [4]. |
| 25 | 24 | trong Pipeline và chọn | trong chuỗi xử lý và chọn |
| 26 | 25 | bộ A là tệp crop_data1.csv và bộ B là tệp crop_data2.csv, cùng tải từ kho GitHub | bộ A và bộ B là hai tệp dữ liệu cùng tải từ kho GitHub |
| 27 | 26 | Thực nghiệm chạy bằng notebook crop.ipynb với Python | Thực nghiệm được thực hiện trong một notebook Jupyter với Python |
| 28 | sửa tiếp, xem mục 3 | seed 42 và n_jobs=1. | seed 42, tính toán chạy một luồng (n_jobs=1). |
| 29 | 26 | Báo cáo sử dụng hai lần chạy outputs/crop_a_02 và outputs/crop_b_02, cấu hình revision 7. Mỗi thư mục lưu dữ liệu sau làm sạch | Mỗi lần chạy là một lượt thực thi toàn bộ notebook trên một bộ dữ liệu; báo cáo dùng hai lần chạy, cho A và cho B, với cùng phiên bản cấu hình. Kết quả đã lưu của mỗi lần chạy gồm dữ liệu sau làm sạch |
| 30 | 26 | Các bảng được đối chiếu với hồ sơ của lần chạy tương ứng. | Các bảng được đối chiếu với kết quả đã lưu của lần chạy tương ứng. |
| 31 | 27 | (độ lệch chuẩn tính với ddof=1) | (độ lệch chuẩn mẫu, mẫu số n − 1) |
| 32 | 32 | độ lệch chuẩn bằng 1 theo ddof=0 | độ lệch chuẩn bằng 1 khi tính với mẫu số n |
| 33 | 33 | Ba giá trị var_smoothing trong lưới | Ba giá trị làm trơn phương sai trong lưới |
| 34 | 33 | nên giá trị 1e-11 được chọn | nên giá trị 10⁻¹¹ được chọn |
| 35 | 33 | Với max_depth = 5, | Với độ sâu tối đa bằng 5, |
| 36 | 33 | kiểm định ghép cặp giữa KNN_final và các mô hình khác được trình bày ở mục 3.4.6. | kiểm định ghép cặp giữa KNN tối ưu với Gaussian NB và Random Forest trên A được trình bày ở mục 3.4.6. |
| 37 | 33 | Với weights="distance", khi | Với trọng số theo khoảng cách (distance), khi |
| 38 | - | chủ yếu do trọng số distance nên | chủ yếu do trọng số theo khoảng cách nên |
| 39 | 38 | ký hiệu start_7. | gọi là Ban đầu-7. Tên gọi các biến thể KNN dùng trong mục 3.4 được giải thích ở Bảng 3.x. |
| 40 | 38 | Trên B, start_7 đạt | Trên B, Ban đầu-7 đạt |
| 41 | 39 | Trên A, start_7 đạt | Trên A, Ban đầu-7 đạt |
| 42 | 19 | trong Pipeline | trong chuỗi xử lý |
| 43 | 38 | start_7 | Ban đầu-7 |
| 44 | 39 | bằng GridSearchCV trên | bằng tìm kiếm lưới trên |
| 45 | 19 | trong Pipeline | trong chuỗi xử lý |
| 46 | 40 | được khảo sát bằng GridSearchCV trên | được khảo sát bằng tìm kiếm lưới trên |
| 47 | 41 | Nhóm dùng SelectKBest với mutual_info_classif, seed 42, | Nhóm dùng bộ chọn k đặc trưng có điểm cao nhất (SelectKBest) với hàm ước lượng mutual information (mutual_info_classif), seed 42, |
| 48 | 41 | Bộ chọn được đặt trong Pipeline nên | Bộ chọn được đặt trong chuỗi xử lý nên |
| 49 | sửa tiếp, xem mục 3 | được đo bằng ablation ở mục tiếp theo. | được đo bằng thí nghiệm bỏ lần lượt từng thay đổi ở mục 3.4.4. |
| 50 | 42 | Bốn biến thể được so sánh trên cùng năm fold. start_7 là cấu hình ban đầu với bảy đặc trưng; tuned_7 là cấu hình tối ưu ở mục 3.4.2; start_5 và tuned_5 bổ sung | Bốn biến thể trong Bảng 3.x được so sánh trên cùng năm fold. Ban đầu-7 là cấu hình ban đầu với bảy đặc trưng; Điều chỉnh-7 là cấu hình tối ưu ở mục 3.4.2; Ban đầu-5 và Điều chỉnh-5 bổ sung |
| 51 | 43 | được chọn làm KNN_final. | được chọn làm KNN tối ưu. |
| 52 | 38 | start_7 | Ban đầu-7 |
| 53 | 38 | tuned_7 | Điều chỉnh-7 |
| 54 | 38 | start_5 | Ban đầu-5 |
| 55 | 38 | tuned_5 | Điều chỉnh-5 |
| 56 | 38 | start_7 | Ban đầu-7 |
| 57 | 38 | tuned_7 | Điều chỉnh-7 |
| 58 | 38 | start_5 | Ban đầu-5 |
| 59 | 38 | tuned_5 | Điều chỉnh-5 |
| 60 | 43 | start_7 → tuned_7 | Ban đầu-7 → Điều chỉnh-7 |
| 61 | 43 | start_7 → start_5 | Ban đầu-7 → Ban đầu-5 |
| 62 | 43 | tuned_7 → tuned_5 | Điều chỉnh-7 → Điều chỉnh-5 |
| 63 | 43 | uniform như start_7, chỉ đổi | uniform như Ban đầu-7, chỉ đổi |
| 64 | 43 | Vì start_7 là một trong 162 cấu hình của lưới và tuned_7 là | Vì Ban đầu-7 là một trong 162 cấu hình của lưới và Điều chỉnh-7 là |
| 65 | 43 | Tương tự, tuned_5 dùng lại | Tương tự, Điều chỉnh-5 dùng lại |
| 66 | 44 | Do đó KNN_final ở cả A và B là tuned_7, | Do đó KNN tối ưu ở cả A và B là Điều chỉnh-7, |
| 67 | 44 | cột start_7 thấp nhất | cột Ban đầu-7 thấp nhất |
| 68 | 44 | giữa tuned_7 và start_5 là | giữa Điều chỉnh-7 và Ban đầu-5 là |
| 69 | 33 | KNN_final | KNN tối ưu |
| 70 | 33 | KNN_final | KNN tối ưu |
| 71 | 33 | KNN_final | KNN tối ưu |
| 72 | 33 | KNN_final | KNN tối ưu |
| 73 | 33 | KNN_final | KNN tối ưu |
| 74 | 33 | KNN_final | KNN tối ưu |
| 75 | 33 | KNN_final | KNN tối ưu |
| 76 | 33 | KNN_final | KNN tối ưu |
| 77 | 33 | KNN_final | KNN tối ưu |
| 78 | 46 | với ba cách brute, KD-Tree | với ba cách vét cạn, KD-Tree |
| 79 | 46 | Nhãn khớp brute | Nhãn khớp vét cạn |
| 80 | 21 | brute | Vét cạn |
| 81 | 21 | brute | Vét cạn |
| 82 | 46 | fit chậm hơn brute ở | fit chậm hơn vét cạn ở |
| 83 | 46 | nên mô hình giữ brute để | nên mô hình giữ cách vét cạn để |
| 84 | 47 | KNN_final không vượt | KNN tối ưu không vượt |
| 85 | 47 | nhất quán: KNN_final có F1 | nhất quán: KNN tối ưu có F1 |
| 86 | 47 | không có mẫu nào chỉ KNN_final dự đoán đúng (kiểm định McNemar chính xác, p ≈ 0,008). | không có mẫu nào chỉ KNN tối ưu dự đoán đúng (kiểm định McNemar chính xác, p ≈ 0,008). Kiểm định McNemar chỉ xét các mẫu mà một mô hình đúng còn mô hình kia sai trên cùng tập test. |
| 87 | 47 | Trên B, KNN_final và Gaussian NB | Trên B, KNN tối ưu và Gaussian NB |
| 88 | 48 | Các giá trị kiểm định được tính từ dự đoán trên tập test và điểm từng fold đã lưu. | Giá trị p được tính bổ sung từ dự đoán trên tập test trong kết quả đã lưu; so sánh theo fold chỉ mang tính mô tả. |
| 89 | 48 | Về độ ổn định, KNN_final có | Về độ ổn định, KNN tối ưu có |
| 90 | 48 | nhóm dùng KNN_final cho | nhóm dùng KNN tối ưu cho |
| 91 | 48 | Sau bước đánh giá, Pipeline KNN_final của từng bộ được lưu bằng joblib thành một gói gồm các thành phần ở Bảng 3.18, tại outputs/crop_a_02/knn_crop.joblib và outputs/crop_b_02/knn_crop.joblib. | Sau bước đánh giá, chuỗi xử lý KNN tối ưu của từng bộ được lưu bằng thư viện joblib thành một gói mô hình gồm các thành phần ở Bảng 3.18 (tệp lưu xem Phụ lục). |
| 92 | 49 | gói mô hình knn_crop.joblib | gói mô hình KNN đã lưu |
| 93 | 49 | Pipeline KNN_final gồm | Chuỗi xử lý KNN tối ưu gồm |
| 94 | 49 | (có thể là passthrough) | (có thể bỏ qua) |
| 95 | 49 | ph thuộc [0, 14] | pH thuộc [0, 14] |
| 96 | 49 | ph bằng 20 | pH bằng 20 |
| 97 | 49 | Mô hình trả về ba nhãn có điểm cao nhất theo predict_proba. | Mô hình trả về ba nhãn có điểm lớp cao nhất (mục 2.3.2). |
| 98 | 49 | Ứng dụng web được xây dựng bằng Streamlit trong tệp app.py, phần xử lý nằm trong demo_core.py. | Ứng dụng minh họa dạng web được xây dựng bằng Streamlit, phần giao diện và phần xử lý tách thành hai tệp (xem Phụ lục). |
| 99 | sửa tiếp, xem mục 3 | Ứng dụng chạy bằng lệnh streamlit run app.py tại thư mục dự án sau khi cài thư viện theo requirements.txt. | Cách cài thư viện và lệnh khởi chạy ứng dụng được ghi ở Phụ lục. |
| 100 | sửa tiếp, xem mục 3 | kiểm định chéo năm fold bằng StratifiedGroupKFold, tiền xử lý trong Pipeline và seed 42. | kiểm định chéo năm fold phân tầng theo nhóm, tiền xử lý đặt trong chuỗi xử lý và seed 42. |
| 101 | 53 | Kiểm định thống kê mới thực hiện cho một số cặp mô hình trên test và theo từng fold, chưa lặp với nhiều seed. | Kiểm định thống kê mới thực hiện cho một số cặp mô hình trên tập test; so sánh theo fold chỉ mang tính mô tả; kết quả chưa được lặp với nhiều seed. |
| 102 | 53 | thực thi notebook và lưu output. | thực thi notebook và lưu kết quả. |
| 103 | sửa tiếp, xem mục 3 | Số liệu trong báo cáo được đối chiếu với CSV và hồ sơ thực nghiệm. | Số liệu trong báo cáo được đối chiếu với kết quả đã lưu; riêng kiểm định McNemar, η² và độ nhọn dư được tính bổ sung từ kết quả đã lưu bằng một đoạn mã riêng, ngoài notebook. |

## 3. Sửa theo QA độc lập (Opus) và chỉnh trình bày

| # | Vị trí | Cũ | Mới |
|---|---|---|---|
| 1 | Bảng PL.1 | Gói mô hình KNN tối ưu của từng bộ (Bảng 3.18) | … (Bảng 3.19) |
| 2 | 3.1.3 | seed 42, tính toán chạy một luồng (n_jobs=1). | seed 42; mọi phép tính chạy trên một luồng xử lý. |
| 3 | 2.2.4 | cách chia phân tầng theo nhóm (StratifiedGroupKFold) | cách chia theo nhóm, phân tầng theo nhãn (StratifiedGroupKFold) |
| 4 | Bảng 2.6 | Chia train/test phân tầng theo nhóm, seed 42 | Chia train/test theo nhóm, phân tầng theo nhãn, seed 42 |
| 5 | KẾT LUẬN | chia train/test theo nhóm đầu vào, kiểm định chéo năm fold phân tầng theo nhóm, … | chia train/test và năm fold kiểm định chéo theo nhóm đầu vào, phân tầng theo nhãn, … |
| 6 | 2.5.2 | độ lệch chuẩn chia cho số fold | độ lệch chuẩn được tính với mẫu số bằng số fold |
| 7 | 3.4.3, Bảng PL.1 | thí nghiệm bỏ lần lượt từng thay đổi | thí nghiệm tách riêng tác động của từng thay đổi |
| 8 | 3.5.3 | Cách cài thư viện … được ghi ở Phụ lục. | Lệnh cài thư viện và lệnh khởi chạy ứng dụng được ghi ở Phụ lục (Bảng PL.1). |
| 9 | KẾT LUẬN | … trên tập test; so sánh theo fold chỉ mang tính mô tả; kết quả chưa được lặp … | … trên tập test, còn so sánh theo fold chỉ mang tính mô tả. Kết quả chưa được lặp … |
| 10 | KẾT LUẬN | Công cụ AI được sử dụng để hỗ trợ … Số liệu trong báo cáo được đối chiếu với kết quả đã lưu; riêng kiểm định McNemar … | rút gọn để KẾT LUẬN vừa 1 trang, giữ đủ ý |
| 11 | Bảng 3.10 | ô cấu hình/đặc trưng dài | rút gọn: "uniform (đồng đều)", "5 đặc trưng có MI cao nhất…" |
| 12 | Bảng 3.19 | cột Khóa: schema_version, pipeline, … | cột Thành phần (tên khóa): "Phiên bản cấu trúc gói (schema_version)"… |
| 13 | Bảng 2.4 | dòng "Số luồng tính toán | 1" | bỏ dòng |
| 14 | 3.3.1 | KNN tối ưu (lần đầu) | KNN tối ưu (mô hình KNN sau tối ưu, xem mục 3.4) |
| 15 | Toàn bài | Ban đầu-7, Điều chỉnh-7… bị ngắt dòng ở dấu gạch | dùng gạch nối không ngắt (37 chỗ) |

Thêm 2 sửa của điều phối: 3.4.1 "cấu hình KNN dùng ở phần minh họa của notebook" → "cấu hình KNN được dùng làm điểm xuất phát của thực nghiệm"; 2.5.1 thêm "Quy trình tổng thể được tóm tắt ở Hình 2.2".
