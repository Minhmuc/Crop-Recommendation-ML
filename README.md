# Khuyến nghị cây trồng bằng KNN – Nhóm 08, học phần Học máy (ICTU)

Đây là **tài liệu duy nhất cần đọc** để mọi thành viên hiểu dự án như nhau, tự chạy được notebook và demo, trình bày và bảo vệ được cả phần của mình lẫn phần của bạn cùng nhóm.

- **Thành viên:** Nguyễn Quang Minh, Nông Hữu Thịnh
- **Giảng viên hướng dẫn:** TS. Nguyễn Tuấn Anh
- **Đề tài:** Khuyến nghị loại cây trồng phù hợp dựa trên đặc điểm thổ nhưỡng và khí hậu
- **Báo cáo:** `baocaoML-v1.docx`, kèm `baocaoML-v1.pdf` (83 trang; phần chính tr. 1–67)
- **Kết quả dùng trong báo cáo:** lần chạy 09, `outputs/crop_a_09` và `outputs/crop_b_09`
- **Thi kết thúc học phần:** 28/12/2026

> **Chạy lại để đối chiếu kết quả?** Đi thẳng tới [mục 11](#11-cài-đặt-và-chạy-lại): lệnh cài đặt, cách chạy và bảng số cần khớp.

---

## Đọc file này thế nào?

| Bạn cần… | Đọc mục |
|---|---|
| Hiểu nhanh toàn bộ dự án trong 5 phút | 1, 8, 9 |
| Hiểu dữ liệu và cách làm | 2 – 7 |
| Cài đặt, chạy notebook, chạy demo | 11, 12 |
| Nắm lý thuyết và ví dụ tính tay để vấn đáp | 6, 7, 14 |
| Chuẩn bị buổi bảo vệ | 15, 16, 17, 20 |
| Tra cứu tệp kết quả | 10 |

## Mục lục

1. [Tóm tắt trong một phút](#1-tóm-tắt-trong-một-phút)
2. [Bài toán](#2-bài-toán)
3. [Cấu trúc thư mục](#3-cấu-trúc-thư-mục)
4. [Dữ liệu](#4-dữ-liệu)
5. [Quy trình tổng thể và notebook](#5-quy-trình-tổng-thể-và-notebook)
6. [Thiết kế thực nghiệm](#6-thiết-kế-thực-nghiệm)
7. [Các mô hình và lưới tham số](#7-các-mô-hình-và-lưới-tham-số)
8. [Kết quả](#8-kết-quả)
9. [Những con số dễ hiểu sai](#9-những-con-số-dễ-hiểu-sai)
10. [Thư mục outputs](#10-thư-mục-outputs)
11. [Cài đặt và chạy lại](#11-cài-đặt-và-chạy-lại)
12. [Ứng dụng demo](#12-ứng-dụng-demo)
13. [Báo cáo](#13-báo-cáo)
14. [Kiến thức nền cần nắm](#14-kiến-thức-nền-cần-nắm)
15. [Hướng dẫn bảo vệ](#15-hướng-dẫn-bảo-vệ)
16. [Câu hỏi vấn đáp thường gặp](#16-câu-hỏi-vấn-đáp-thường-gặp)
17. [Luyện thực hành tại chỗ](#17-luyện-thực-hành-tại-chỗ)
18. [Giới hạn và hướng phát triển](#18-giới-hạn-và-hướng-phát-triển)
19. [Phân công](#19-phân-công)
20. [Checklist trước buổi bảo vệ](#20-checklist-trước-buổi-bảo-vệ)
21. [Thuật ngữ](#21-thuật-ngữ)
22. [Sử dụng AI](#22-sử-dụng-ai)

---

## 1. Tóm tắt trong một phút

- **Đầu vào:** 7 chỉ số `N, P, K, temperature, humidity, ph, rainfall`. **Đầu ra:** tên cây trồng (`label`). Đây là bài toán **phân loại đa lớp có giám sát**.
- **Hai bộ dữ liệu, thực nghiệm riêng, không gộp:** bộ A có 2.200 mẫu, 22 lớp, các lớp tách rõ. Bộ B (Karnataka, Ấn Độ) có 9.940 mẫu, 18 lớp, các lớp chồng lấn và lệch số mẫu.
- **Vai trò các mô hình:** KNN là phương pháp chính. Gaussian Naive Bayes là **mô hình cơ sở (baseline)**. Decision Tree và Random Forest dùng để **đối chiếu**.
- **Cách đánh giá:** chia tập train/test 80/20, kiểm định chéo 5 fold trên tập train. Mỗi mô hình dùng **một cấu hình chung cho hai bộ**, chọn bằng F1 macro kiểm định chéo trung bình của A và B. Tập test không tham gia bước chọn.
- **Tối ưu KNN:** chấm 162 cấu hình, chọn trong 72 cấu hình bỏ phiếu đồng đều và k > 1. Kết quả: **k = 15, Manhattan, MinMaxScaler, bỏ phiếu đồng đều, đủ 7 đặc trưng**.
- **Kết quả trên tập test:** KNN đạt F1 macro **98,16% trên A** (đúng 432/440) và **80,67% trên B** (đúng 1.658/1.988).
- **So với baseline:** trên B, KNN cao hơn Gaussian NB 3,59 điểm phần trăm F1 macro; tỷ lệ đúng 83,40% so với 78,22%, khác biệt có ý nghĩa thống kê (McNemar, p < 0,001). Trên A, KNN thấp hơn 1,38 điểm, khác biệt không còn ý nghĩa sau hiệu chỉnh Bonferroni.
- **Mô hình tốt nhất trên B:** Random Forest (89,33%). KNN là đối tượng nghiên cứu của đề tài và giải thích được dự đoán qua các mẫu láng giềng.
- **Sản phẩm:** notebook `crop.ipynb`, báo cáo `baocaoML-v1.docx`, mô hình `knn_crop.joblib`, ứng dụng web Streamlit `app.py`.

**Câu trả lời một dòng khi bị hỏi "dự án làm gì?":**
> Dùng KNN gợi ý cây trồng từ 7 chỉ số đất và khí hậu. Nhóm đánh giá trên một bộ dễ và một bộ khó, tối ưu KNN bằng kiểm định chéo, và chỉ ra KNN mạnh ở đâu, yếu ở đâu so với ba mô hình khác.

**Sáu con số phải thuộc:**

| | A | B |
|---|---|---|
| Số mẫu / số lớp | 2.200 / 22 | 9.940 / 18 |
| KNN, F1 macro kiểm định chéo | 97,50 ± 0,95% | 78,53 ± 2,14% |
| KNN, F1 macro trên tập test | 98,16% | 80,67% |

---

## 2. Bài toán

| Mục | Nội dung |
|---|---|
| Loại bài toán | Phân loại đa lớp, học có giám sát |
| Đơn vị quan sát | Một bản ghi gồm 7 chỉ số đất, khí hậu và một nhãn cây trồng |
| Đầu vào | `N, P, K` (hàm lượng dinh dưỡng đất), `temperature` (°C), `humidity` (%), `ph` (0–14), `rainfall` (mm) |
| Đầu ra | Một nhãn cây trồng, kèm top-3 nhãn có nhiều phiếu nhất |
| Chỉ số chính | **F1 macro**: mỗi lớp có trọng số ngang nhau |
| Chỉ số phụ | Accuracy, precision macro, recall macro, ma trận nhầm lẫn, chỉ số theo lớp |
| Mô hình cơ sở | Gaussian Naive Bayes |

**Vì sao chọn F1 macro?** Bộ B lệch lớp: coconut và banana có 1.200 mẫu, kidneybeans và mothbeans chỉ 200. Accuracy bị các lớp lớn chi phối, còn F1 macro tính mọi lớp ngang nhau nên lộ ra lớp nhỏ bị dự đoán kém. Với KNN trên test B, Accuracy là 83,40% còn F1 macro là 80,67%.

**Phạm vi:** bài toán học máy trên dữ liệu công khai, chưa phải công cụ tư vấn canh tác. Hai bộ không đại diện cho điều kiện Việt Nam.

---

## 3. Cấu trúc thư mục

### Sản phẩm chính

| Tệp / thư mục | Nội dung |
|---|---|
| `baocaoML-v1.docx`, `baocaoML-v1.pdf` | **Báo cáo cuối – bản in** theo mẫu ICTU |
| `crop.ipynb` | **Notebook chính** (213 ô, 144 ô mã): dữ liệu → khảo sát → huấn luyện → tối ưu → đánh giá → lưu mô hình → gợi ý top-3 |
| `app.py` | Giao diện web Streamlit |
| `demo_core.py` | Phần xử lý của demo: nạp mô hình, kiểm tra đầu vào, top-3, láng giềng, sinh mẫu |
| `.streamlit/config.toml` | Màu và font của demo |
| `data/crop_data1.csv` | Dữ liệu bộ A |
| `data/karnataka_crop_dataset_V2.csv` | Dữ liệu bộ B ([mô tả chi tiết cả hai bộ](data/README.md)) |
| `outputs/crop_a_09`, `outputs/crop_b_09` | **Kết quả dùng trong báo cáo**: CSV, hình, mô hình |
| `requirements.txt` | Thư viện và phiên bản |
| `docs/hinh_bao_cao/nhom08ML/`, `docs/scripts_bao_cao/nhom08ML/` | Hình của báo cáo (có tệp `.drawio`) và script dựng hình, dựng báo cáo |

### Tài liệu cũ hoặc phụ (không lấy số liệu)

| Tệp | Ghi chú |
|---|---|
| `nhom08ML.docx`, `nhom08ML.pdf`, `mau*.docx` | Bản báo cáo trước `baocaoML-v1` và tệp mẫu |
| `data/crop_data2.csv` | Dữ liệu của giai đoạn trước, giữ để đối chiếu |
| `crop_ml_crop_a_10.zip`, `crop_ml_crop_b_10.zip` | Lần thử bộ B với 22 cây (18 cây chung và 4 cây rút ngẫu nhiên). Nhóm không chọn, xem [câu 5](#16-câu-hỏi-vấn-đáp-thường-gặp) |
| `backups/` | Bản sao lưu trên máy, không đưa lên Git |

---

## 4. Dữ liệu

### 4.1. Nguồn

| | Bộ A | Bộ B |
|---|---|---|
| Tệp | `crop_data1.csv` | `karnataka_crop_dataset_V2.csv` |
| Nơi tải | [GitHub KRUTHIKTR](https://github.com/KRUTHIKTR/Crop-Recommendation-System-Using-Machine-Learning/tree/main/Datasets) | [Kaggle, R Megha Ganesh](https://www.kaggle.com/datasets/rmeghaganesh/karnataka-crop-dataset-for-ml-models) |
| Giấy phép | MIT | CC BY-SA 4.0 |
| Bản chất | Trùng mô tả với [Crop Recommendation Dataset trên Kaggle](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset) | **Dữ liệu bán tổng hợp** cho bang Karnataka, theo mô tả của tác giả |

SHA-256 của hai tệp được ghi trong `config.json` và `data/README.md`.

### 4.2. Đọc một dòng dữ liệu

Mỗi dòng là một lần ghi điều kiện đất, khí hậu kèm tên cây. Ví dụ một dòng rice của mỗi bộ, cùng khoảng giá trị trên tập train:

| Cột | Ý nghĩa | Một dòng rice của A | Khoảng của A | Một dòng rice của B | Khoảng của B |
|---|---|---|---|---|---|
| `N` | Nitơ trong đất | 90 | 0–140 | 92,48 | 15–199,89 |
| `P` | Phospho trong đất | 42 | 5–145 | 41,41 | 20,01–79,98 |
| `K` | Kali trong đất | 43 | 5–205 | 52,45 | 15,02–199,96 |
| `temperature` | Nhiệt độ (°C) | 20,88 | 8,83–43,68 | 26,72 | 15,14–37,99 |
| `humidity` | Độ ẩm tương đối (%) | 82,00 | 14,26–99,98 | 86,64 | 30,01–95 |
| `ph` | pH đất | 6,50 | 3,50–9,94 | 6,99 | 5,5–8 |
| `rainfall` | Lượng mưa (mm) | 202,94 | 20,21–298,56 | 556,06 | 53,74–3.676 |

**Dễ bị hỏi về đơn vị:** A ghi N, P, K là tỷ lệ và không nêu đơn vị. Tác giả B chỉ ghi kg/ha cho N. `humidity` là độ ẩm tương đối, nguồn không nói là độ ẩm đất.

### 4.3. Kích thước và chất lượng

| Bộ | Mẫu trong tệp gốc | Mẫu sử dụng | Số lớp | Ô thiếu | Dòng không hợp lệ | Dòng trùng | Mẫu mỗi lớp | Train / Test |
|---|---|---|---|---|---|---|---|---|
| A | 2.200 (22 cây) | 2.200 | 22 | 0 | 0 | 0 | 100 | 1.760 / 440 |
| B | 21.960 (39 cây) | 9.940 | 18 | 0 | 0 | 0 | 200–1.200 | 7.952 / 1.988 |

"Dòng không hợp lệ" gồm: giá trị không hữu hạn, N/P/K/rainfall âm, humidity ngoài [0, 100], ph ngoài [0, 14]. Notebook còn tìm các dòng sao chép có chỉnh số: A không có dòng nào; B chỉ ghi 2 chữ số thập phân nên phép kiểm tra này không áp dụng.

- **A** cân bằng: 80 mẫu train và 20 mẫu test mỗi lớp.
- **B** lệch: coconut và banana 1.200, mango 1.140, maize 960, papaya 840, pigeonpeas 680, coffee 600, cotton 520, rice 440, chickpea 320, năm lớp 280 (blackgram, grapes, mungbean, pomegranate, watermelon), muskmelon 240, kidneybeans và mothbeans 200.

### 4.4. Vì sao bộ B giữ 18 cây?

Tệp gốc của B có 39 cây và 11 cột đầu vào. Nhóm giữ **7 chỉ số giống A** và **18 cây có mặt trong cả hai bộ**, để hai thực nghiệm có cùng đầu vào và cùng nhóm cây trồng. Tiêu chí chỉ dựa vào tên cột và tên cây, áp dụng trước khi huấn luyện.

- 4 cây của A không có trong B: apple, jute, lentil, orange.
- 4 cột của B không đưa vào mô hình: loại đất, mùa vụ, huyện, vùng. Cột huyện chỉ dùng cho phép kiểm tra theo huyện (mục 8.7).
- Hai bộ huấn luyện và chấm riêng nên **không cần bằng số lớp**.

### 4.5. Vì sao không gộp hai bộ?

Hai bộ không có mẫu nào trùng nhau và mô tả điều kiện khác nhau dưới cùng một tên cây. Trung vị lượng mưa của rice trên tập train là 233,4 mm ở A và 643,9 mm ở B. Lượng mưa của B ghi theo mùa vụ, còn A không nêu kỳ tích lũy. Gộp lại sẽ trộn hai cách ghi số liệu, nên mỗi bộ có một mô hình riêng.

### 4.6. Nhận xét khảo sát quan trọng

- **B khó hơn A vì các lớp chồng lấn.** Hai lớp gọi là giao nhau khi khoảng min–max của chúng có phần chung ở cả 7 đặc trưng, tính trên toàn bộ mẫu. B có 22/153 cặp như vậy (14,38%), A chỉ có 4/231 cặp (1,73%).
- **Ba nhóm khó của B:** banana–coconut–papaya; blackgram–mungbean–chickpea–pigeonpeas; muskmelon–watermelon.
- **K cao là đặc điểm thật.** Trên A, IQR gắn cờ 160 giá trị K (9,09% tập train), đều thuộc apple và grapes. Nhóm giữ lại vì chính các giá trị này giúp tách hai lớp.
- **Tương quan cao nhất:** P–K trên A (0,736), N–K trên B (0,788).
- **Thang đo rất khác nhau.** Trên B, pH nằm trong 5,5–8,0 còn lượng mưa trải tới 3.676 mm, nên KNN cần chuẩn hóa. Trên A, tác động nhỏ hơn nhiều (mục 7.2).
- **Cấu trúc của B:** 9.940 mẫu thuộc 242 tổ hợp cây–huyện–mùa vụ. Khi chia ngẫu nhiên, mọi mẫu test đều có mẫu cùng tổ hợp trong tập train.

**Ví dụ một cặp giao nhau: rice và jute trên A.** Đây là cặp KNN nhầm nhiều nhất trên A. Khoảng min–max tính trên toàn bộ 100 mẫu mỗi lớp:

| | N | P | K | Nhiệt độ | Độ ẩm | pH | Lượng mưa |
|---|---|---|---|---|---|---|---|
| rice | 60–99 | 35–60 | 35–45 | 20,0–26,9 | 80,1–85,0 | 5,0–7,9 | **182,6–298,6** |
| jute | 60–100 | 35–60 | 35–45 | 23,1–27,0 | 70,9–89,9 | 6,0–7,5 | **150,2–199,8** |

Ba cột N, P, K gần như trùng khít, nên không giúp phân biệt. Lượng mưa tách tốt nhất: chỉ chung đoạn 182,6–199,8 mm. Mẫu rơi vào đoạn này hoặc ở sát hai đầu là mẫu khó.

---

## 5. Quy trình tổng thể và notebook

```text
Đọc A, B ─► Lọc B còn 18 cây, 7 đầu vào ─► Kiểm tra chất lượng, loại trùng ─► Chọn bộ (DATA_MODE)
   ─► Chia tập train/test (80/20) ─► Tạo 5 fold trên tập train
   ─► Khảo sát dữ liệu (chỉ trên tập train)
   ─► Chấm lưới KNN trên CẢ HAI bộ ─► Chọn một cấu hình chung ─► GNB / DT / RF theo cùng cách
   ─► So bốn biến thể KNN + mutual information ─► Đường cong học tập ─► So cách tìm láng giềng
   ─► Chốt mô hình (ghi selection.json) ─► ĐÁNH GIÁ TEST ─► Phân tích lỗi
   ─► Lưu knn_crop.joblib ─► Nạp lại, kiểm tra ─► Gợi ý top-3 ─► Đối chiếu A/B ─► Đóng gói
```

| Giai đoạn | Mục notebook | Nội dung |
|---|---|---|
| 1. Bài toán và dữ liệu | 1–3 | Phát biểu bài toán; cấu hình (`DATA_MODE`, `RUN_VERSION`, seed…); đọc A/B, lọc B, kiểm tra thiếu, miền giá trị, trùng, dòng sao chép có chỉnh số |
| | 4 | Chia tập train/test theo nhóm, tạo 5 fold, lưu `split.json` |
| | 5 | Khảo sát **chỉ trên tập train**: thống kê, histogram, tương quan, boxplot, IQR |
| 2. Xây dựng và so sánh | 6 | KNN minh họa: tự đếm phiếu 5 láng giềng và đối chiếu với `predict_proba` |
| | 7–8 | Chấm 162 cấu hình KNN trên hai bộ, chọn theo quy tắc hai bước; xem chênh lệch train–kiểm định theo k |
| | 9 | Gaussian NB, Decision Tree, Random Forest trên cùng các fold |
| 3. Tối ưu và lựa chọn | 10 | Bốn biến thể KNN và mutual information |
| | 11 | Đường cong học tập; so sánh brute / KD-Tree / Ball-Tree |
| | 12 | Tổng hợp kiểm định chéo, ghi `selection.json`; kiểm định theo huyện trên B |
| 4. Đánh giá và sử dụng | 13–14 | Đánh giá test, ma trận nhầm lẫn, phân tích lỗi |
| | 15–17 | Lưu Pipeline, nạp lại, so khớp dự đoán, kiểm tra đầu vào sai, gợi ý top-3 |
| 5. Tổng hợp | 18–21 | Đối chiếu hai bộ, bảng cho báo cáo, đóng gói zip, tài liệu tham khảo |

---

## 6. Thiết kế thực nghiệm

### 6.1. Tham số cố định

| Tham số | Giá trị |
|---|---|
| `SEED` | 42 |
| `TEST_SIZE` | 0,20 |
| `N_SPLITS` | 5 |
| `N_JOBS` | 1 (để kết quả lặp lại được) |
| `GROUP_DECIMALS` | 6 |
| `K_VALUES` | 1, 3, 5, 7, 9, 11, 15, 21, 31 |
| `SELECTED_FEATURE_COUNT` | 5 |
| `GAP_TOLERANCE` | 0,001 (0,1 điểm phần trăm) |
| `SCORING` | accuracy, precision macro, recall macro, F1 macro |

### 6.2. Chia dữ liệu

1. Làm tròn 7 đặc trưng đến 6 chữ số; các dòng cùng giá trị thuộc **một nhóm**.
2. Chia theo nhóm, phân tầng theo nhãn, 20% làm tập test.
3. Trên tập train, `StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=42)` tạo 5 fold dùng chung cho mọi mô hình.
4. Notebook tự kiểm tra: tập train và tập test không chung nhóm, mọi fold đủ lớp.

**Ví dụ phân tầng.** Mỗi lớp được chia riêng theo tỷ lệ 80/20, rồi phần train chia tiếp thành 5 phần gần bằng nhau:

| Lớp | Tổng | Tập train | Tập test |
|---|---|---|---|
| Mỗi lớp của A | 100 | 80 (mỗi phần khoảng 16 mẫu, thực tế 14–18) | 20 |
| coconut của B | 1.200 | 960 | 240 |
| rice của B | 440 | 352 | 88 |
| kidneybeans của B | 200 | 160 | 40 |

Với A, phần kiểm định của một fold có 1.760 / 5 = 352 mẫu, đủ 22 lớp; bốn phần còn lại có 1.408 mẫu.

Kích thước mỗi fold: A có 1.408 mẫu train / 352 mẫu kiểm định; B có 6.361–6.362 / 1.590–1.591.

**Lưu ý trung thực:** trên hai bộ này mỗi nhóm chỉ có một dòng, nên chia theo nhóm tương đương chia phân tầng theo dòng. Bước này là **biện pháp phòng ngừa** khi dữ liệu có bản ghi lặp (báo cáo mục 2.2.4).

### 6.3. Chọn cấu hình: một cấu hình chung cho hai bộ

Điểm của một cấu hình = trung bình cộng F1 macro kiểm định chéo trên A và trên B.

- **Ba mô hình đối chiếu:** lấy cấu hình điểm cao nhất.
- **KNN, quy tắc hai bước:**
  1. Trong 72 cấu hình được xét (bỏ phiếu đồng đều, k > 1), giữ các cấu hình kém mức cao nhất không quá 0,1 điểm phần trăm.
  2. Trong nhóm đó, lấy cấu hình có **chênh lệch train–kiểm định nhỏ nhất**.

Áp dụng: có ba cấu hình trong ngưỡng, đều dùng Manhattan và MinMaxScaler.

| k | Điểm trung bình A và B (%) | Chênh lệch train–kiểm định (điểm %) | |
|---|---|---|---|
| 5 | 88,03 | 4,31 | Điểm cao nhất |
| 11 | 88,00 | 2,79 | |
| **15** | **88,02** | **2,22** | **Được chọn** |

**Tính tay cho KNN được chọn.** F1 macro trên phần kiểm định của năm fold ở B là 76,34; 81,40; 79,55; 75,76; 79,59.

1. Trung bình của B: (76,34 + 81,40 + 79,55 + 75,76 + 79,59) / 5 = **78,53**.
2. Độ lệch chuẩn: năm hiệu với trung bình là −2,19; 2,87; 1,02; −2,77; 1,06. Bình phương, lấy trung bình được 4,57, căn bậc hai là **2,14**.
3. Điểm chung hai bộ: (97,50 + 78,53) / 2 ≈ **88,02**.
4. Chênh lệch train–kiểm định: A là 97,90 − 97,50 = 0,40; B là 82,58 − 78,53 = 4,05; trung bình ≈ **2,22**.

(Phép tính dùng số đã làm tròn nên có thể lệch 0,01.)

**Hiểu đúng bước 2.** Ba cấu hình k = 5, 11, 15 có điểm kiểm định gần ngang nhau. Chênh lệch ở k = 15 nhỏ hơn chủ yếu do phiếu tự bầu chiếm tỷ trọng ít hơn (1/15 so với 1/5). Trên B, khi bỏ phiếu tự bầu, F1 train của k = 5 là 77,78% và của k = 15 là 78,43%, đều sát điểm kiểm định. Vì vậy bước 2 thực chất ưu tiên k lớn hơn trong nhóm ngang điểm, để kết quả dựa vào nhiều láng giềng hơn. Đây không phải bằng chứng k = 15 dự đoán tốt hơn k = 5.

Tự kiểm tra quy tắc này bằng đoạn mã [S10](#s10-tự-áp-dụng-quy-tắc-chọn-k--15-không-huấn-luyện), không cần huấn luyện.

### 6.4. Huấn luyện diễn ra thế nào?

Với **mỗi cấu hình**, `GridSearchCV` lặp 5 lần, mỗi lần giữ một phần làm phần kiểm định:

1. Học bộ chuẩn hóa **chỉ trên phần train của fold**. MinMaxScaler học min, max; StandardScaler học trung bình, độ lệch chuẩn. Hai mô hình cây không có bước này.
2. Biến đổi phần train, rồi cho mô hình học (`fit`).
3. Dùng đúng các giá trị đã học ở bước 1 để biến đổi phần kiểm định, dự đoán và chấm F1 macro.

Sau 5 lần: lấy trung bình, ghi vào bảng điểm. Chấm xong cả lưới trên A và B thì chọn cấu hình chung, rồi `fit` lại **một lần trên toàn bộ tập train** để có mô hình cuối. Tập test chỉ dùng sau bước này.

**Số lần huấn luyện khi tìm cấu hình** = số cấu hình × 5 fold × 2 bộ:

| Mô hình | Phép tính | Số lần `fit` |
|---|---|---|
| KNN | 162 × 5 × 2 | 1.620 |
| Gaussian NB | 3 × 5 × 2 | 30 |
| Decision Tree | 6 × 5 × 2 | 60 |
| Random Forest | 4 × 5 × 2 | 40 (mỗi lần 200 cây) |

**Mô hình học được gì sau `fit`?**

| Mô hình | Thứ được lưu lại |
|---|---|
| KNN | Min, max của 7 cột; toàn bộ mẫu train đã chuẩn hóa, xếp vào KD-Tree. KNN không có trọng số để học |
| Gaussian NB | Với mỗi lớp: tỷ lệ lớp, 7 trung bình, 7 phương sai. Bộ A có 22 × 7 = 154 trung bình và 154 phương sai |
| Decision Tree | Các câu hỏi dạng "đặc trưng ≤ ngưỡng?". Cây của A có 28 lá, của B có 139 lá, cùng sâu 10 |
| Random Forest | 200 cây. Độ sâu trung bình 15,1 trên A và 25,9 trên B |

**Tham số và siêu tham số:** trung bình của Gaussian NB, ngưỡng của cây là **tham số**, học từ dữ liệu. k, độ sâu cây, số cây là **siêu tham số**, chọn bằng kiểm định chéo.

### 6.5. Chống rò rỉ và chống "nhìn test"

- Bộ chuẩn hóa và bộ chọn đặc trưng nằm **trong `Pipeline`**, chỉ học từ phần train của từng fold.
- Khảo sát dữ liệu chỉ làm trên tập train. Riêng thống kê cặp giao nhau và khoảng giá trị rice–jute ở mục 4.6 tính trên toàn bộ mẫu để mô tả dữ liệu, không dùng để chọn cấu hình.
- `guard_training` **chặn huấn luyện lại** khi đã có `comparison.csv` hoặc `test_predictions.csv`.
- `selection.json` được ghi **trước** khi đánh giá test.
- **Giới hạn cần nói thật:** các mẫu của A và B đã được xem trong quá trình phát triển, nên tập test không phải dữ liệu hoàn toàn mới. Ngưỡng 0,1 điểm cũng được đặt khi đã biết điểm của lưới (báo cáo mục 3.6.2).

---

## 7. Các mô hình và lưới tham số

### 7.1. Lưới tham số

| Mô hình | Vai trò | Lưới tham số | Số cấu hình | Được chọn |
|---|---|---|---|---|
| KNN | Phương pháp chính | thang đo ∈ {giữ gốc, StandardScaler, MinMaxScaler} × 9 giá trị k × trọng số ∈ {uniform, distance} × khoảng cách ∈ {Euclidean, Manhattan, Minkowski p = 3} | 162 (xét 72) | k = 15, Manhattan, MinMaxScaler, uniform |
| Gaussian NB | Mô hình cơ sở | StandardScaler + `var_smoothing` ∈ {1e-11, 1e-9, 1e-7} | 3 | 1e-11 |
| Decision Tree | Đối chiếu | `max_depth` ∈ {None, 5, 10} × `min_samples_leaf` ∈ {1, 3} | 6 | độ sâu 10, tối thiểu 1 mẫu/lá |
| Random Forest | Đối chiếu | 200 cây; `max_depth` ∈ {None, 10} × `min_samples_leaf` ∈ {1, 2} | 4 | không giới hạn độ sâu, tối thiểu 1 mẫu/lá |

- KNN tìm láng giềng bằng **KD-Tree**, cố định cho mọi cấu hình.
- Cấu hình KNN **ban đầu** (Ban đầu-7): StandardScaler, k = 5, Euclidean, uniform, đủ 7 đặc trưng.
- Trong tệp kết quả, `KNN_final` là biến thể KNN cuối. Vì biến thể được chọn là `tuned_7`, `KNN_final` **trùng hoàn toàn** với `KNN`; báo cáo và demo chỉ gọi là KNN.

Các ví dụ dưới đây dùng chung **mẫu ví dụ của demo và notebook**: N = 85, P = 40, K = 40, 26 °C, độ ẩm 80%, pH 6,5, lượng mưa 200 mm. Mẫu này do nhóm đặt ra nên **không có nhãn thật**.

### 7.2. KNN: nguyên lý và ví dụ tính tay

**Ý tưởng:** mẫu có điều kiện giống nhau thường hợp cùng loại cây. Lúc `fit`, KNN lưu dữ liệu train. Khi có mẫu mới: chuẩn hóa → tính khoảng cách tới các mẫu train → lấy 15 mẫu gần nhất → mỗi mẫu bầu một phiếu cho cây của nó → cây nhiều phiếu nhất thắng.

**Bước 1. Chuẩn hóa MinMax:** x′ = (x − min) / (max − min), với min, max lấy từ tập train. Ví dụ N trên A: (85 − 0) / (140 − 0) = 0,6071. Lượng mưa: (200 − 20,21) / (298,56 − 20,21) = 0,6459.

**Bước 2. Khoảng cách Manhattan:** cộng trị tuyệt đối các hiệu của 7 chỉ số, d = Σ|x′ⱼ − z′ⱼ|. So mẫu mới với hai mẫu train của A, một jute và một rice, đều là mẫu gần nhất của lớp mình:

| Chỉ số | Mẫu mới | x′ | jute gần nhất | Hiệu | rice gần nhất | Hiệu |
|---|---|---|---|---|---|---|
| N | 85 | 0,6071 | 90 | 0,0357 | 85 | 0,0000 |
| P | 40 | 0,2500 | 40 | 0,0000 | 37 | 0,0214 |
| K | 40 | 0,1750 | 39 | 0,0050 | 39 | 0,0050 |
| Nhiệt độ | 26 | 0,4928 | 25,73 | 0,0078 | 24,53 | 0,0422 |
| Độ ẩm | 80 | 0,7669 | 81,86 | 0,0217 | 82,74 | 0,0319 |
| pH | 6,5 | 0,4658 | 6,63 | 0,0197 | 6,36 | 0,0211 |
| Lượng mưa | 200 | 0,6459 | 191,97 | 0,0289 | 224,68 | 0,0887 |
| **Khoảng cách** | | | | **0,1188** | | **0,2104** |

Mẫu jute gần hơn. Cũng cặp này, khoảng cách Euclidean đến mẫu jute là căn bậc hai của tổng bình phương các hiệu, bằng 0,0553.

**Bước 3. Xếp 15 láng giềng và đếm phiếu** (J = jute, R = rice, từ gần đến xa):

```text
J 0,119 | J 0,170 | J 0,171 | J 0,172 | J 0,182 | J 0,201 | J 0,204 | J 0,207
R 0,210 | J 0,215 | R 0,219 | R 0,222 | J 0,231 | J 0,239 | R 0,242
```

jute 11/15 = 73,33%, rice 4/15 = 26,67%. Mô hình A gợi ý **jute (Đay)**, đúng như demo hiện.

**Đổi k thì phiếu đổi thế nào?** Cùng mẫu này:

| k | 1 | 3 | 5 | 11 | 15 | 31 |
|---|---|---|---|---|---|---|
| Trên A | jute 1 | jute 3 | jute 5 | jute 9, rice 2 | **jute 11, rice 4** | jute 20, rice 11 |
| Trên B | rice 1 | maize 2, rice 1 | maize 3, rice 2 | rice 7, maize 4 | **maize 8, rice 7** | rice 21, maize 10 |

Trên A kết quả ổn định. Trên B nhãn đổi qua lại vì mẫu nằm ở vùng giáp ranh maize và rice; 8/15 so với 7/15 phải đọc là **gần ngang nhau**.

**Vì sao phải chuẩn hóa? Nhìn ngay trên mẫu này ở B.** So với mẫu rice gần nhất, chênh lệch gốc của K là 2,94 và của lượng mưa là 168,61:

| | Tổng 7 hiệu | Riêng lượng mưa | Tỷ trọng | 15 phiếu |
|---|---|---|---|---|
| Thang gốc | 175,07 | 168,61 | 96,31% | maize 15 |
| Sau MinMax | 0,1953 | 0,0465 | 23,83% | maize 8, rice 7 |

Ở thang gốc, KNN gần như chỉ so lượng mưa. Sau chuẩn hóa, cả 7 chỉ số cùng có tiếng nói.

Lợi ích này rõ trên B. Trên A, MinMaxScaler chỉ hơn thang gốc 0,06 điểm (97,50% so với 97,44%), vì lượng mưa của A chỉ chiếm khoảng 28% khoảng cách ở thang gốc, còn ở B là khoảng 75%.

**Lý do chọn từng siêu tham số.** Mỗi bảng chỉ đổi một thứ, phần còn lại giữ như cấu hình được chọn (F1 macro kiểm định chéo, %):

| Đổi thang đo | A | B | Trung bình |
|---|---|---|---|
| Giữ thang gốc | 97,44 | 71,70 | 84,57 |
| StandardScaler | 96,42 | 77,13 | 86,78 |
| **MinMaxScaler** | 97,50 | 78,53 | **88,02** |

| Đổi khoảng cách | A | B | Trung bình |
|---|---|---|---|
| Minkowski p = 3 | 95,94 | 72,94 | 84,44 |
| Euclidean | 96,62 | 74,81 | 85,72 |
| **Manhattan** | 97,50 | 78,53 | **88,02** |

| Đổi k (trích 6 trong 9 giá trị) | A | B | Trung bình | Chênh train–kiểm định |
|---|---|---|---|---|
| 1 | 97,80 | 76,04 | 86,92 | 13,08 |
| 5 | 98,06 | 78,00 | 88,03 | 4,31 |
| 11 | 97,67 | 78,33 | 88,00 | 2,79 |
| **15** | 97,50 | 78,53 | **88,02** | **2,22** |
| 21 | 96,99 | 77,86 | 87,43 | 2,09 |
| 31 | 96,53 | 76,70 | 86,61 | 1,80 |

- **Vì sao Manhattan hợp hơn?** Euclidean bình phương từng hiệu, nên một chỉ số lệch nhiều chi phối cả khoảng cách; p = 3 còn mạnh hơn. Manhattan cộng thẳng. Đây là giải thích theo cơ chế; căn cứ chọn là điểm kiểm định chéo.
- **Vì sao k = 15?** k = 5, 11, 15 có điểm gần bằng nhau, k = 15 có chênh lệch train–kiểm định nhỏ nhất (mục 6.3). Từ k = 21, điểm bắt đầu giảm rõ.
- **uniform hay distance?** uniform cho mỗi láng giềng một phiếu; distance cho trọng số 1/khoảng cách. Nhóm loại distance vì điểm train luôn 100% (mục 9).
- **Ưu điểm:** dễ giải thích, không cần học trọng số, thêm mẫu là dùng được. **Nhược điểm:** phải giữ toàn bộ mẫu train, nhạy với thang đo, coi 7 chỉ số quan trọng như nhau.

### 7.3. Gaussian Naive Bayes

**Nguyên lý:** với mỗi cây, học trung bình μ và phương sai σ² của từng chỉ số. Khi dự đoán, tính xem mẫu mới "khớp" với phân bố chuẩn của cây nào nhất. Mô hình giả định 7 chỉ số độc lập với nhau khi đã biết cây, nên các mức khớp được nhân lại; lấy logarit thì thành phép cộng:

```text
điểm(cây) = ln P(cây) + Σ ln N(xⱼ; μⱼ, σⱼ²)
ln N(x; μ, σ²) = −½ · [ ln(2πσ²) + (x − μ)²/σ² ]
```

**Ví dụ trên A.** Mỗi cây có 80/1.760 mẫu train nên ln P(cây) = ln(1/22) = −3,091. Xét lượng mưa 200 mm:

| | μ | σ | (x − μ)/σ | ln N |
|---|---|---|---|---|
| jute | 175,81 | 15,06 | 1,61 | −4,921 |
| rice | 237,18 | 34,67 | −1,07 | −5,040 |

Cộng đủ 7 chỉ số và ln P: jute **−21,48**, rice **−22,40**; cây đứng thứ ba là coffee, −34,77. jute cao hơn nên Gaussian NB cũng chọn jute. Đổi ra xác suất: chênh 0,92 tức jute có khả năng gấp e^0,92 ≈ 2,5 lần rice, khoảng 72% so với 28%.

(Ví dụ tính ở thang gốc cho dễ theo dõi. StandardScaler cộng cùng một hằng số vào điểm của mọi cây nên thứ hạng giữ nguyên.)

- **Siêu tham số:** `var_smoothing` cộng một lượng rất nhỏ vào phương sai để phép chia ổn định. Ba giá trị đã thử cho điểm bằng nhau, notebook lấy giá trị đầu tiên, 1e-11.
- **Ưu điểm:** học rất nhanh, ít tham số, hợp làm mốc so sánh. **Nhược điểm:** kém khi chỉ số trong lớp lệch khỏi phân bố chuẩn, như lượng mưa của B.

### 7.4. Decision Tree

**Nguyên lý:** cây đặt lần lượt các câu hỏi "chỉ số ≤ ngưỡng?". Ở mỗi nút, thuật toán thử các ngưỡng và chọn phép chia làm **độ hỗn tạp Gini** giảm nhiều nhất. Gini = 1 − Σp², bằng 0 khi nút chỉ còn một loại cây.

**Ví dụ phép chia đầu tiên của cây trên A:** lượng mưa ≤ 30,18 mm?

1. Nút gốc có 22 lớp bằng nhau: Gini = 1 − 22 × (1/22)² = **0,9545**.
2. Nhánh "đúng" có 80 mẫu, toàn muskmelon: Gini = 0.
3. Nhánh "sai" có 1.680 mẫu của 21 lớp bằng nhau: Gini = 1 − 1/21 = 0,9524.
4. Gini sau khi chia: (80 × 0 + 1.680 × 0,9524) / 1.760 = **0,9091**, giảm 0,0455.

Đây là mức thấp nhất đạt được ở nút gốc. Vài phép chia khác cũng cho 0,9091, ví dụ K ≤ 65 hay P ≤ 107,5; thuật toán lấy một trong số đó.

Mẫu ví dụ đi hết 10 câu hỏi. Câu cuối là "lượng mưa ≤ 199,962 mm?", mẫu có 200 mm nên rẽ sang nhánh chỉ gồm rice. Vì vậy cây dự đoán **rice**, khác KNN.

- **Siêu tham số:** `max_depth` giới hạn số câu hỏi liên tiếp, `min_samples_leaf` là số mẫu tối thiểu ở lá. Độ sâu 5 quá nông: F1 kiểm định trên A chỉ 31,22%. Không giới hạn độ sâu thì trên B thấp hơn độ sâu 10 (83,89% so với 85,93%).
- **Ưu điểm:** đọc được luật, không cần chuẩn hóa. **Nhược điểm:** dễ quá khớp, thay đổi nhỏ ở dữ liệu có thể đổi cả nhánh.

### 7.5. Random Forest

**Nguyên lý:** trồng 200 cây khác nhau rồi lấy trung bình xác suất. Các cây khác nhau nhờ hai nguồn ngẫu nhiên:

1. **Bootstrap:** mỗi cây học trên một mẫu rút có hoàn lại, cùng cỡ với tập train. Mỗi lần rút chứa khoảng 63% số mẫu khác nhau.
2. **Chọn đặc trưng ngẫu nhiên:** mỗi nút chỉ xét √7, làm tròn xuống còn 2 đặc trưng.

Từng cây có thể sai ở chỗ khác nhau; lấy trung bình làm các sai lệch bù trừ cho nhau.

**Ví dụ trên A:** với mẫu ví dụ, 101 cây chọn rice và 99 cây chọn jute; xác suất trung bình là rice 50,5%, jute 49,5%. Rừng chọn rice nhưng gần như ngang nhau.

- **Siêu tham số:** 200 cây cố định; không giới hạn độ sâu và tối thiểu 1 mẫu/lá có điểm trung bình cao nhất (93,38%).
- **Ưu điểm:** điểm cao nhất trên B. **Nhược điểm:** khó giải thích từng dự đoán, tệp nặng, ghi nhớ phần train (F1 train 100%).

### 7.6. Một mẫu, bốn mô hình

| Mô hình | Trên A | Căn cứ |
|---|---|---|
| KNN | jute | 11/15 láng giềng là jute |
| Gaussian NB | jute | Điểm −21,48 so với −22,40 |
| Decision Tree | rice | Lượng mưa 200 mm > 199,962 mm |
| Random Forest | rice | 50,5% so với 49,5% |

**Vì sao khác nhau?** Lượng mưa cao nhất của jute trong toàn bộ A là 199,8 mm, nên mẫu 200 mm nằm ngay ngoài mép jute. Xét riêng hai cây này thì phía đó chỉ còn rice.

- **Hai mô hình cây** đặt ngưỡng trên từng chỉ số, nên tận dụng được mốc này.
- **KNN** chỉ đo độ gần. Trong tập train của A, đoạn 180–200 mm có 36 mẫu jute và 17 mẫu rice, đoạn 200–220 mm có 9 mẫu rice và không có jute. Mẫu 200 mm ở sát đám jute dày hơn, sáu chỉ số còn lại của hai cây lại gần giống nhau, nên phần lớn láng giềng là jute.

Kết quả của hai mô hình cây ở đây cũng mong manh: mẫu chỉ vượt ngưỡng 0,04 mm, giảm lượng mưa còn 199,9 mm thì cả hai chuyển sang jute.

Trong 3 lỗi **rice → jute** trên tập test, một mẫu có đúng tình huống này: lượng mưa 200,83 mm, nhãn thật rice, KNN đoán jute, còn Decision Tree và Random Forest đoán đúng. Hai mẫu kia có lượng mưa 192,32 và 186,75 mm, nằm trong đoạn chung của hai cây.

> **Nếu giảng viên hỏi "vậy đáp án nào đúng?":** mẫu do nhóm đặt ra nên không có nhãn thật để chấm. Kết luận về chất lượng phải dựa vào tập test, nơi KNN đúng 432/440 và Random Forest đúng 437/440.

<details>
<summary><b>Tự kiểm lại ví dụ KNN bằng mã</b> (chạy sau đoạn <a href="#s0-khởi-tạo-chạy-đầu-tiên">S0</a>, đặt <code>BO = "a"</code>)</summary>

```python
mau = pd.Series({"N": 85, "P": 40, "K": 40, "temperature": 26, "humidity": 80, "ph": 6.5, "rainfall": 200}, dtype=float)
lo, hi = X_train.min(), X_train.max()
hieu = ((X_train - mau) / (hi - lo)).abs()          # hiệu của từng chỉ số sau MinMax
d = hieu.sum(axis=1).sort_values(kind="stable")      # khoảng cách Manhattan
gan = d.index[:15]                                   # đổi 15 thành k khác để xem phiếu đổi
print(pd.DataFrame({"khoang_cach": d[:15].round(4), "cay": y_train[gan]}))
print(y_train[gan].value_counts())
print(hieu.loc[gan[0]].round(4))                     # hiệu của láng giềng gần nhất
```

</details>

---

## 8. Kết quả

Toàn bộ số liệu lấy từ `outputs/crop_a_09` và `outputs/crop_b_09`.

### 8.1. So sánh mô hình

**Kiểm định chéo (F1 macro, trung bình ± SD, %):**

| Mô hình | A | B |
|---|---|---|
| **KNN** | 97,50 ± 0,95 | 78,53 ± 2,14 |
| Gaussian NB | 99,37 ± 0,45 | 76,66 ± 1,17 |
| Decision Tree | 97,85 ± 0,51 | 85,93 ± 0,68 |
| Random Forest | **99,42 ± 0,40** | **87,34 ± 0,48** |

**Tập test:**

| Mô hình | A: Accuracy (%) | A: F1 macro (%) | A: đúng | B: Accuracy (%) | B: F1 macro (%) | B: đúng |
|---|---|---|---|---|---|---|
| **KNN** | 98,18 | 98,16 | 432/440 | 83,40 | 80,67 | 1.658/1.988 |
| Gaussian NB | 99,55 | **99,54** | 438/440 | 78,22 | 77,08 | 1.555/1.988 |
| Decision Tree | 96,36 | 96,39 | 424/440 | 89,69 | 87,20 | 1.783/1.988 |
| Random Forest | 99,32 | 99,32 | 437/440 | 91,50 | **89,33** | 1.819/1.988 |

**Kiểm định McNemar của KNN với từng mô hình trên tập test:**

| So với | A: chỉ KNN đúng / chỉ mô hình kia đúng | p | B: chỉ KNN đúng / chỉ mô hình kia đúng | p |
|---|---|---|---|---|
| Gaussian NB | 0 / 6 | 0,031 | 235 / 132 | < 0,001 |
| Decision Tree | 13 / 5 | 0,096 | 85 / 210 | < 0,001 |
| Random Forest | 2 / 7 | 0,18 | 41 / 202 | < 0,001 |

Có sáu phép so sánh nên phải hiệu chỉnh Bonferroni (nhân p với 6). Ba khác biệt trên B vẫn có ý nghĩa ở mức 0,05; khác biệt với Gaussian NB trên A thì không (0,031 × 6 ≈ 0,19).

### 8.2. Chênh lệch train–kiểm định (dấu hiệu quá khớp)

| Mô hình | A: train → kiểm định (%) | Chênh | B: train → kiểm định (%) | Chênh |
|---|---|---|---|---|
| **KNN** | 97,90 → 97,50 | 0,40 | 82,58 → 78,53 | 4,05 |
| Gaussian NB | 99,47 → 99,37 | 0,10 | 77,44 → 76,66 | 0,78 |
| Decision Tree | 98,76 → 97,85 | 0,91 | 90,21 → 85,93 | 4,28 |
| Random Forest | 100,00 → 99,42 | 0,58 | 100,00 → 87,34 | 12,66 |

### 8.3. KNN trước và sau tối ưu

| Cấu hình | A: kiểm định (%) | A: chênh | B: kiểm định (%) | B: chênh | B: train sau khi bỏ phiếu tự bầu (%) |
|---|---|---|---|---|---|
| Ban đầu: k = 5, Euclidean, StandardScaler | 97,03 ± 1,07 | 1,08 | 74,44 ± 1,20 | 9,05 | 74,14 |
| Điểm cao nhất: k = 5, Manhattan, MinMaxScaler | 98,06 ± 0,54 | 0,72 | 78,00 ± 1,26 | 7,91 | 77,78 |
| **Được chọn: k = 15, Manhattan, MinMaxScaler** | 97,50 ± 0,95 | 0,40 | 78,53 ± 2,14 | 4,05 | 78,43 |

- So với ban đầu, F1 kiểm định tăng **0,47 điểm trên A** và **4,08 điểm trên B**.
- Mức tăng chủ yếu nhờ **Manhattan và MinMaxScaler** (+1,03 điểm trên A, +3,56 điểm trên B khi giữ k = 5).
- Tăng k từ 5 lên 15 làm A giảm 0,56 điểm, B tăng 0,52 điểm. Trung bình gần như giữ nguyên, còn chênh lệch train–kiểm định thu hẹp.

### 8.4. Bốn biến thể: tối ưu cấu hình và chọn đặc trưng

| Tên trong báo cáo | Tên trong CSV | A: F1 kiểm định (%) | B: F1 kiểm định (%) |
|---|---|---|---|
| Ban đầu-7 | `start_7` | 97,03 ± 1,07 | 74,44 ± 1,20 |
| **Điều chỉnh-7** | `tuned_7` | **97,50 ± 0,95** | **78,53 ± 2,14** |
| Ban đầu-5 | `start_5` | 96,51 ± 1,10 | 75,89 ± 0,68 |
| Điều chỉnh-5 | `tuned_5` | 97,14 ± 0,66 | 76,97 ± 0,69 |

| Thay đổi | A (điểm %) | B (điểm %) |
|---|---|---|
| Tối ưu cấu hình, giữ 7 đặc trưng | +0,47 | +4,08 |
| Chọn 5 đặc trưng, giữ cấu hình ban đầu | −0,52 | +1,44 |
| Chọn 5 đặc trưng, giữ cấu hình tối ưu | −0,37 | −1,56 |

**Kết luận:** tối ưu cấu hình đóng góp nhiều nhất. Với cấu hình tối ưu, bỏ bớt đặc trưng làm giảm điểm trên cả hai bộ, nên KNN giữ đủ 7 đặc trưng.

### 8.5. Mutual information (trên tập train)

| Đặc trưng | A (hạng) | B (hạng) |
|---|---|---|
| humidity | 1,732 (1) | 1,029 (3) |
| K | 1,652 (2) | 1,474 (1) |
| rainfall | 1,633 (3) | 0,509 (5) |
| P | 1,320 (4) | 0,590 (4) |
| N | 1,002 (5) | 1,286 (2) |
| temperature | 0,996 (6) | 0,413 (6) |
| ph | 0,709 (7) | 0,338 (7) |

### 8.6. Đường cong học tập và tốc độ tìm láng giềng

| Bộ | Số mẫu train mỗi fold | F1 macro kiểm định (%) |
|---|---|---|
| A | 352 → 704 → 1.056 → 1.408 | 92,75 → 95,76 → 96,79 → 97,50 |
| B | 1.590 → 3.181 → 4.771 → 6.362 | 70,86 → 75,32 → 77,37 → 78,53 |

Trên B, điểm kiểm định vẫn tăng khi thêm mẫu, nhưng điểm train chỉ đạt 82,58%. Thêm mẫu cùng loại khó đưa B lên gần A; mô hình cần thêm đặc trưng.

KD-Tree truy vấn nhanh nhất: 67,42 ms cho 1.590 mẫu của B, so với 101,91 ms của brute. Ba cách tìm cho **cùng nhãn dự đoán**.

### 8.7. Phân tích lỗi và kiểm tra theo huyện

- **A:** KNN sai 8/440 mẫu, trong đó 3 mẫu **rice → jute**. Hai lớp này có khoảng N, P, K gần trùng nhau.
- **B:** KNN sai 330/1.988 mẫu. **91,82% lỗi** thuộc 22 cặp lớp giao nhau ở cả 7 đặc trưng. Nhiều nhất là coconut → banana (44), papaya → banana (38), muskmelon → watermelon (23), mungbean → blackgram (20).
- **70 mẫu test của B bị cả bốn mô hình dự đoán sai**, nên 7 đặc trưng chưa đủ để tách những mẫu này.

**Chia fold theo huyện trên B** (phần kiểm định chỉ gồm huyện chưa gặp):

| Mô hình | F1 macro, chia ngẫu nhiên (%) | F1 macro, chia theo huyện (%) |
|---|---|---|
| KNN | 78,56 | **73,98** |
| Gaussian NB | 76,76 | 71,50 |
| Decision Tree | 85,97 | 81,19 |
| Random Forest | 87,39 | 84,05 |

Con số 73,98% sát hơn với tình huống dùng mô hình ở một huyện mới. Cột "chia ngẫu nhiên" lệch nhẹ so với bảng 8.1 vì tính trên dự đoán gộp của năm fold.

---

## 9. Những con số dễ hiểu sai

| Hiện tượng | Giải thích |
|---|---|
| **KNN trên B chênh 4,05 điểm giữa train và kiểm định** | Phần lớn do **phiếu tự bầu**: khi chấm lại phần train, mỗi mẫu là láng giềng gần nhất của chính nó nên có sẵn 1/15 phiếu đúng. Bỏ phiếu này, điểm train còn 78,43%, sát điểm kiểm định 78,53%. |
| **k = 15 có "giảm quá khớp" không?** | Nói đúng là **thu hẹp chênh lệch train–kiểm định**. k lớn làm phiếu tự bầu nhẹ đi, nên điểm train sát chất lượng thực hơn. Mức tăng điểm dự đoán chủ yếu đến từ Manhattan và MinMaxScaler. |
| **Độ lệch chuẩn của KNN trên B tăng từ 1,20 lên 2,14** | Đúng là đánh đổi. Báo cáo có nêu ở mục 3.4.2 và 3.4.4. |
| **Có cấu hình KNN điểm cao hơn mà không chọn** | k = 11 với trọng số theo khoảng cách đạt trung bình 88,47%, hơn 0,45 điểm. Nhóm loại từ trước vì điểm train của kiểu trọng số này luôn 100%, không dùng được bước so chênh lệch. |
| **Random Forest đạt 100% trên phần train** | Cây không giới hạn độ sâu ghi nhớ mẫu train. Mô hình quá khớp nhiều nhất trên B (chênh 12,66 điểm) nhưng điểm kiểm định vẫn cao nhất. |
| **F1 trên test B cao hơn kiểm định chéo 2,14 điểm** | Mô hình cuối học trên toàn bộ tập train, nhiều hơn mỗi fold 25% số mẫu. Mức chênh cũng cùng cỡ với độ lệch chuẩn giữa các fold. |
| **Demo hiện "Ngô 8/15"** | Là **số phiếu láng giềng**, không phải xác suất trồng thành công. |
| **Điểm trên A cao, B thấp** | B có nhiều cặp lớp chồng lấn hơn (22 so với 4). Đây là khác biệt của dữ liệu; hai bộ dùng cùng quy trình và cùng cấu hình. |
| **Có rò rỉ dữ liệu không?** | Bước chuẩn hóa và chọn đặc trưng nằm trong Pipeline, không có mẫu trùng giữa tập train và tập test. Riêng B có mẫu cùng huyện ở cả hai tập, nên nhóm kiểm tra thêm theo huyện và báo cáo con số 73,98%. |

---

## 10. Thư mục outputs

Mỗi thư mục `outputs/crop_<a|b>_09` có cùng bộ tệp:

| Nhóm | Tệp | Nội dung |
|---|---|---|
| Hồ sơ chạy | `config.json`, `python_runtime.json` | Seed, tham số, quy tắc chọn, phiên bản thư viện và Python, SHA-256 dữ liệu |
| | `split.json` | `sample_id` của tập train/test, các fold, danh sách lớp |
| | `selection.json` | Mô hình tốt nhất theo kiểm định chéo, cấu hình KNN cuối; ghi **trước khi đánh giá test** |
| Dữ liệu | `dataset_used.csv` | Dữ liệu đã dùng; số thứ tự dòng chính là `sample_id` |
| | `loc_bo_b.csv`, `chat_luong_hai_nguon.csv`, `chong_lap_hai_nguon.csv`, `truoc_sau_bo_trung.csv`, `dong_sao_chep_da_bo.csv` | Bước lọc B, chất lượng, chồng lặp và loại trùng |
| Khảo sát | `thong_ke_train.csv`, `tuong_quan_train.csv`, `ngoai_lai_iqr_train.csv`, `class_distribution.png`, `feature_*.png`, `features_by_crop.png` | Khảo sát trên tập train |
| Huấn luyện | `knn_cv.csv` | Điểm của 162 cấu hình KNN trên bộ đang chạy |
| | `*_cau_hinh_chung.csv` | Điểm từng cấu hình trên A, trên B và trung bình; căn cứ chọn cấu hình chung |
| | `cv_summary.csv`, `*_cv_raw.csv`, `kich_thuoc_fold.csv` | Tổng hợp kiểm định chéo, điểm từng fold |
| | `knn_qua_khop_theo_k.*`, `knn_truoc_sau_khac_phuc.csv` | Chênh lệch train–kiểm định theo k; ba mốc của KNN |
| | `*_search.joblib` | Kết quả tìm kiếm lưới, dùng khi `RESTORE_SEARCHES = True` |
| Tối ưu | `knn_ablation*`, `mutual_information_train.*`, `knn_learning_curve.*`, `neighbors_benchmark*.csv` | Bốn biến thể, mutual information, đường cong học tập, tốc độ tìm láng giềng |
| Đánh giá | `comparison.csv` | **Bảng tổng hợp chính**: train, kiểm định chéo, test |
| | `bon_chi_so_train_cv_test.csv` | Bốn chỉ số trên ba phần dữ liệu |
| | `test_predictions.csv` | Dự đoán của mọi mô hình trên từng mẫu test |
| | `*_classification_report.csv`, `*_confusion_matrix.png`, `knn_confused_pairs.csv` | Chỉ số theo lớp, ma trận nhầm lẫn, cặp hay nhầm |
| | `kiem_dinh_theo_huyen.csv` (chỉ B) | Kết quả khi chia fold theo huyện |
| Mô hình | `knn_crop.joblib` | Gói mô hình cho demo |

**Cấu trúc `knn_crop.joblib`** (một `dict`): `pipeline` (KNN đã fit trên toàn bộ tập train), `features` (thứ tự 7 đặc trưng), `classes`, `training_bounds` (min/max từng đặc trưng trên tập train), `config`, `selection`, `versions`.

---

## 11. Cài đặt và chạy lại

### 11.1. Cài đặt (một lần)

Cần **Python 3.12**. Mở PowerShell tại thư mục dự án:

```powershell
py -3.12 -m venv .venv
```

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Kiểm tra trước khi chạy:
- `data/` có `crop_data1.csv` và `karnataka_crop_dataset_V2.csv`; thiếu thì notebook báo `FileNotFoundError` ngay ở mục 2.
- `outputs/` có `crop_a_09` và `crop_b_09` nếu muốn xem kết quả hoặc chạy demo.

### 11.2. Chạy lại notebook

1. Mở `crop.ipynb`, chọn kernel `.venv\Scripts\python.exe`.
2. **Trước khi chạy ô nào**, sửa ô cấu hình ở mục 2:

   ```python
   DATA_MODE = 'nguon_a'   # chạy A trước, sau đó đổi thành 'nguon_b'
   RUN_VERSION = '11'      # số mới, để không đụng kết quả lần 09
   ```

3. Chọn **Run All**. Kết quả lưu ở `outputs/crop_a_11`.
4. Khởi động lại kernel, đổi `DATA_MODE = 'nguon_b'`, giữ nguyên `RUN_VERSION`, chạy lại. Kết quả lưu ở `outputs/crop_b_11`.
5. So `comparison.csv` với bảng ở mục 11.3.

Thời gian đo trên máy Ryzen 7 5800H: khoảng **5 phút cho A, 11 phút cho B**.

### 11.3. Kết quả phải khớp

Cột `cv_f1_macro` và `test_f1_macro` trong `comparison.csv` (đơn vị trong tệp là 0–1, bảng dưới đã đổi sang %):

| Mô hình | A: kiểm định | A: test | B: kiểm định | B: test |
|---|---|---|---|---|
| KNN | 97,50 | 98,16 | 78,53 | 80,67 |
| Gaussian NB | 99,37 | 99,54 | 76,66 | 77,08 |
| Decision Tree | 97,85 | 96,39 | 85,93 | 87,20 |
| Random Forest | 99,42 | 99,32 | 87,34 | 89,33 |

Seed 42 và `n_jobs = 1` cho kết quả lặp lại khi dùng đúng phiên bản trong `requirements.txt`. Chỉ thời gian đo thay đổi theo máy.

### 11.4. Khi notebook báo lỗi

Notebook **cố ý báo lỗi** để chống ghi đè:

| Lỗi | Nguyên nhân | Cách xử lý |
|---|---|---|
| `Test đã được đánh giá…` | Thư mục đã có `comparison.csv` hoặc `test_predictions.csv` | Đặt `RUN_VERSION` mới, khởi động lại kernel |
| `Đã có kết quả … nạp lại hoặc giữ riêng…` | Đã có `<model>_search.joblib` | Đặt `RUN_VERSION` mới, hoặc `RESTORE_SEARCHES = True` nếu kernel tắt giữa chừng |
| `Thư mục đã có cấu hình khác…` | Đổi tham số nhưng dùng lại số cũ | Đặt `RUN_VERSION` mới |

**Không xóa hoặc sửa `outputs/crop_*_09`**: demo và báo cáo dùng hai thư mục này.

Trên Windows, log có thể hiện vài dòng `KeyError` của `resource_tracker` (joblib) khi dọn tệp tạm. Các dòng này không ảnh hưởng kết quả.

---

## 12. Ứng dụng demo

### 12.1. Chạy

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Trình duyệt mở `http://localhost:8501`. Ứng dụng **chỉ nạp mô hình đã lưu** ở lần 09, không huấn luyện lại. Tắt bằng `Ctrl + C` trong cửa sổ PowerShell.

### 12.2. Giao diện

| Thành phần | Chức năng |
|---|---|
| **Bộ dữ liệu** | Chuyển giữa bộ A và B, mỗi bộ có mô hình riêng |
| **Mô hình (chọn được nhiều)** | Bật một hoặc nhiều mô hình: KNN (mặc định), Gaussian NB, Decision Tree, Random Forest. Bật nhiều thì mỗi mô hình có một thẻ kết quả đặt cạnh nhau cho cùng một mẫu, mẫu test có thêm nhãn đúng/sai, bên dưới là căn cứ của từng mô hình. Đang có kết quả thì đổi lựa chọn sẽ chạy lại ngay. Ba mô hình so sánh nạp từ `*_search.joblib` đã lưu, không huấn luyện lại |
| Tab **Gợi ý cây trồng** | Mở trang thì bảy ô để trống, chữ mờ trong ô là khoảng của tập train. Tự nhập, hoặc điền nhanh bằng một trong ba nút: |
| | • **Mẫu thật từ tập test**: lấy ngẫu nhiên một mẫu test; chạy xong hiện nhãn thật và đúng/sai của từng mô hình |
| | • **Ngẫu nhiên trong khoảng**: sinh từng giá trị trong khoảng min–max của tập train |
| | • **Mẫu ví dụ**: N = 85, P = 40, K = 40, 26 °C, 80%, pH 6,5, 200 mm (cùng mẫu với notebook) |
| | Nút **Gợi ý cây trồng**: chạy mô hình. Còn ô trống thì báo thiếu chỉ số nào. Đổi bộ dữ liệu hoặc điền mẫu khác thì kết quả cũ được xóa, bấm lại để chạy |
| | Khung **Cây trồng được gợi ý**: tối đa 3 cây có phiếu, ghi số láng giềng bỏ phiếu. Cảnh báo khi giá trị ngoài khoảng tập train hoặc có nhãn đồng điểm |
| | Hàng **15 mẫu gần nhất bỏ phiếu**: 15 vòng tròn xếp từ gần đến xa, màu viền theo cây. Mục **Xem chi tiết 15 mẫu gần nhất** mở ra khoảng cách và 7 chỉ số. Phần này chỉ có ở KNN |
| | **Mỗi mô hình dựa vào đâu?** Gaussian NB: bảng so mẫu với trung bình ± độ lệch chuẩn của cây hạng 1 và hạng 2, mỗi yếu tố nghiêng về cây nào, kể cả số mẫu train. Decision Tree: các câu hỏi đã đi qua, số mẫu train trong nhóm cuối, báo khi mẫu rất sát một ngưỡng và cây được chọn nếu trả lời ngược lại. Random Forest: thanh chia phiếu của 200 cây quyết định. Các mô hình chọn khác nhau thì có thêm dòng nêu phiếu chia giữa các cây đó |
| Tab **Dữ liệu** | Hai bộ dữ liệu, 7 chỉ số, 4 bước xử lý, biểu đồ cho thấy vì sao B khó hơn. Mở thêm: số mẫu từng cây, vì sao không gộp hai bộ |
| Tab **Mô hình** | KNN 4 bước, huấn luyện và đánh giá, cấu hình được chọn, bốn mô hình được so sánh. Mở thêm: vì sao k = 15, tối ưu được bao nhiêu |
| Tab **Kết quả** | Điểm của KNN trên tập test, so sánh bốn mô hình, F1 train – kiểm định – test, phần rút ra. Mở thêm: ma trận nhầm lẫn, đường cong học tập |

**Tên cây:** demo hiện tên tiếng Việt, báo cáo dùng nhãn tiếng Anh gốc. Các cặp dễ quên: jute = Đay, blackgram = Đậu mười, mungbean = Đậu xanh, mothbeans = Đậu ô đầu, chickpea = Đậu gà, pigeonpeas = Đậu triều, kidneybeans = Đậu tây, lentil = Đậu lăng, muskmelon = Dưa lưới.

**Kiểm tra đầu vào:** đủ 7 trường, số hữu hạn; N, P, K, rainfall không âm; humidity trong [0, 100], ph trong [0, 14].

### 12.3. Kịch bản demo 2 phút

| Bước | Thao tác | Kết quả mong đợi | Nói gì |
|---|---|---|---|
| 1 | **Bộ A**, bấm **Mẫu ví dụ**, rồi **Gợi ý cây trồng** | Đay 11/15, Lúa 4/15 | "Trong 15 láng giềng gần nhất có 11 mẫu jute và 4 mẫu rice. Đây cũng là cặp KNN hay nhầm nhất trên A." |
| 2 | Xem hàng 15 vòng tròn, mở **Xem chi tiết 15 mẫu gần nhất** | 11 vòng Đay, 4 vòng Lúa; bảng 15 dòng | "KNN giải thích dự đoán bằng chính các mẫu này." |
| 3 | Chuyển **Bộ B**, giữ nguyên số, bấm **Gợi ý cây trồng** | Ngô 8/15, Lúa 7/15 | "Cùng đầu vào nhưng kết quả khác, vì B không có cây đay và lúa của B có lượng mưa cao hơn. Hai cây chênh một phiếu nên coi là gần ngang nhau." |
| 4 | Bấm **Mẫu thật từ tập test**, rồi **Gợi ý cây trồng** | Thẻ gợi ý kèm thông báo đúng hoặc sai | "Mô hình chưa học mẫu này. Trên B, KNN đúng 1.658/1.988 mẫu test." |
| 5 | Về **Bộ A**, bấm **Mẫu ví dụ**, sửa **Lượng mưa** thành 900, bấm **Gợi ý cây trồng** | Cảnh báo ngoài khoảng [20,21; 298,56] | "Mô hình vẫn trả lời nhưng cảnh báo vì dữ liệu train không có vùng này." |
| 6 | Mở tab **Mô hình**, rồi **Kết quả** | k = 15, Manhattan, MinMax; bảng so sánh bốn mô hình | "Hai bộ dùng chung cấu hình, huấn luyện riêng." |

Nếu bước 4 ra **sai** (trên B khoảng 1/6 số mẫu): dùng luôn để nói về phân tích lỗi, ví dụ coconut–banana. **Phương án dự phòng:** chụp sẵn màn hình các bước trên.

---

## 13. Báo cáo

`baocaoML-v1.docx` (kèm `baocaoML-v1.pdf`, 83 trang) theo mẫu ICTU:

| Phần | Trang in | Nội dung chính |
|---|---|---|
| Đầu báo cáo | i–x | Lời cảm ơn, mục lục, phân công, danh mục, Mở đầu |
| Chương 1 | 1–19 | Cơ sở lý thuyết: học máy, dữ liệu, tiền xử lý, tổng quát hóa, ba mô hình đối chiếu, đánh giá |
| Chương 2 | 20–32 | Bài toán, dữ liệu, KNN, quy tắc chọn cấu hình, quy trình huấn luyện, thiết kế demo |
| Chương 3 | 33–66 | Khảo sát dữ liệu, kết quả, phân tích lỗi, tối ưu KNN, demo, thảo luận và hạn chế |
| Kết luận | 67 | Kết quả, hạn chế, hướng phát triển |
| Tài liệu tham khảo | 68 | 13 nguồn |
| Phụ lục A–C | 69–72 | Mã nguồn, khai báo AI, kết quả theo fold và theo lớp |

**Bản đồ "tiêu chí chấm → nằm ở đâu trong báo cáo":**

| Tiêu chí | Mục báo cáo | Trang |
|---|---|---|
| Phát biểu bài toán, mục tiêu – chỉ số | 2.1, Bảng 2.1 | 20–21 |
| Nguồn, từ điển dữ liệu | 2.2.1–2.2.2, Bảng 2.2–2.3 | 21–22 |
| Làm sạch, chống rò rỉ | 2.2.3–2.2.4 | 22–23 |
| Nguyên lý KNN | 2.3.1–2.3.3 | 24–26 |
| Quy tắc chọn cấu hình | 2.3.4, Bảng 2.4 | 27–28 |
| Mô hình cơ sở và đối chiếu | 1.5, 2.4, Bảng 2.5 | 14–16, 28 |
| Chia dữ liệu, môi trường, chạy lại | 3.1, Bảng 3.1 | 33–34 |
| Khảo sát, chất lượng dữ liệu | 3.2, Hình 3.1–3.6, Bảng 3.2–3.4 | 34–40 |
| Kiểm định chéo, quá khớp | 3.3.1–3.3.2, Bảng 3.5–3.8 | 40–44 |
| Test, so với baseline, McNemar | 3.3.3, Bảng 3.9, Hình 3.7 | 44–46 |
| So với nghiên cứu khác | 3.3.3, Bảng 3.10 | 46–47 |
| Phân tích lỗi, kiểm tra theo huyện | 3.3.4, Bảng 3.11–3.12, Hình 3.8–3.9 | 47–50 |
| Hạn chế ban đầu – giải pháp | 3.4.1, Bảng 3.13–3.14 | 50–52 |
| Tối ưu siêu tham số | 3.4.2, Bảng 3.15–3.16, Hình 3.10–3.11 | 52–56 |
| Chọn đặc trưng, đóng góp từng thay đổi | 3.4.3–3.4.4, Bảng 3.17–3.18 | 56–58 |
| Đường cong học tập, tốc độ | 3.4.5, Bảng 3.19–3.20, Hình 3.12 | 58–60 |
| Lựa chọn mô hình cuối | 3.4.6 | 60–61 |
| Demo | 2.6, 3.5, Hình 3.13–3.14, Bảng 3.22 | 30–31, 61–64 |
| Thảo luận, hạn chế | 3.6, Bảng 3.23 | 64–66 |
| Sử dụng AI | Phụ lục B, Bảng B.1 | 70 |

---

## 14. Kiến thức nền cần nắm

Nguyên lý và ví dụ của **KNN, Gaussian NB, Decision Tree, Random Forest** ở [mục 7](#7-các-mô-hình-và-lưới-tham-số); cách huấn luyện ở mục 6.4. Mục này gồm các khái niệm dùng chung. Chi tiết hơn ở Chương 1–2 của báo cáo.

**k nhỏ và k lớn.** k nhỏ nhạy với nhiễu, dễ quá khớp. k lớn làm ranh giới lớp mờ đi, dễ dưới khớp. Trên B, k = 1 chênh 23,96 điểm giữa train và kiểm định, k = 31 chỉ còn 3,45 điểm nhưng điểm kiểm định giảm còn 76,70%.

**Khoảng cách Minkowski** bậc p: d(x, z) = (Σ|xⱼ − zⱼ|ᵖ)^(1/p). p = 1 là **Manhattan**, p = 2 là **Euclidean**. Ví dụ hai hiệu 0,3 và 0,4: Manhattan = 0,7; Euclidean = √(0,09 + 0,16) = 0,5.

**Chi phí tìm láng giềng.** Brute tính khoảng cách tới mọi mẫu, tốn O(n·d) cho mỗi lần dự đoán. KD-Tree chia không gian thành cây nhị phân để bỏ qua vùng xa, hiệu quả khi số chiều thấp như 7.

**Phiếu tự bầu.** Khi chấm lại phần train, mỗi mẫu cách chính nó 0 đơn vị nên luôn là láng giềng gần nhất và tự bầu cho mình. Với k = 1 hoặc trọng số theo khoảng cách, điểm train luôn 100% (trừ khi có mẫu trùng đầu vào khác nhãn). Với bỏ phiếu đồng đều, phiếu này chiếm 1/k. Ví dụ minh họa với k = 15: một mẫu có 14 láng giềng khác, 7 cùng lớp và 7 thuộc một lớp khác. Tính cả phiếu của mình thì thắng 8–7; bỏ đi thì hòa 7–7.

**Chuẩn hóa thang đo.** KNN cộng chênh lệch của các đặc trưng, nên đặc trưng có số lớn lấn át đặc trưng số nhỏ. Trên tập train B ở thang gốc, riêng lượng mưa chiếm khoảng 75% khoảng cách Manhattan.
- **MinMaxScaler:** (x − min)/(max − min) → về [0, 1].
- **StandardScaler (z-score):** (x − μ)/σ → mọi cột có trung bình 0, độ lệch chuẩn 1.
- Ví dụ pH 6,5 trên B: MinMax cho (6,5 − 5,5)/(8 − 5,5) = 0,4.
- Điểm kiểm định cao nhất trên B trong 72 cấu hình được xét: MinMaxScaler 78,53% (k = 15), StandardScaler 77,13% (k = 15), thang gốc 72,57% (k = 5). Bảng ở mục 7.2 giữ k = 15 nên thang gốc là 71,70%.
- Mẫu mới nằm ngoài khoảng train sẽ cho giá trị ngoài [0, 1]; demo vẫn dự đoán và hiện cảnh báo.

**Kiểm định chéo 5 fold.** Chia tập train thành 5 phần; lần lượt học trên 4, kiểm định trên 1; báo cáo trung bình ± SD. Dùng để **chọn cấu hình**. Phân tầng giữ tỷ lệ các lớp ở mỗi fold gần với toàn tập. Ví dụ tính tay ở mục 6.3.

**Rò rỉ dữ liệu.** Thông tin của phần kiểm định hoặc tập test lọt vào bước học, làm điểm bị thổi phồng. Ví dụ: tính min/max trên toàn bộ dữ liệu trước khi chia. Phòng tránh bằng Pipeline và khảo sát chỉ trên tập train.

**Chỉ số.** Accuracy = số đúng / tổng. Với lớp c: precision = TP/(TP+FP), recall = TP/(TP+FN), F1 = 2TP/(2TP+FP+FN). **F1 macro** = trung bình F1 các lớp. Tính tay cho KNN trên tập test:

| Lớp | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| rice (A) | 17 | 0 | 3 | 17/17 = 100% | 17/20 = 85,0% | 34/37 = 91,89% |
| jute (A) | 20 | 3 | 0 | 20/23 = 87,0% | 20/20 = 100% | 40/43 = 93,02% |
| banana (B) | 234 | 82 | 6 | 234/316 = 74,1% | 234/240 = 97,5% | 468/556 = 84,17% |

Đọc dòng banana: tìm được gần hết banana thật (recall cao), nhưng nhiều mẫu coconut và papaya bị gán nhầm thành banana (precision thấp). Ba mẫu rice bị nhầm chính là ba FP của jute.

**Kiểm định McNemar.** So **tỷ lệ đúng** (accuracy) của hai mô hình trên cùng tập test, không so F1 macro; chỉ nhìn các mẫu mà một mô hình đúng và mô hình kia sai. Ví dụ KNN và Gaussian NB trên A: có 6 mẫu như vậy, cả 6 đều do Gaussian NB đúng. Nếu hai mô hình ngang nhau, khả năng lệch hẳn về một phía như thế là p = 2 × (1/2)⁶ = 0,031. **Hiệu chỉnh Bonferroni:** làm 6 phép so sánh thì nhân p với 6, được 0,19 > 0,05, nên chưa đủ căn cứ kết luận khác biệt.

**Mutual information (MI).** Đo mức phụ thuộc giữa một đặc trưng và nhãn, kể cả phi tuyến; bằng 0 khi độc lập. `SelectKBest` giữ 5 đặc trưng MI cao nhất, đặt trong Pipeline nên chọn lại ở từng fold.

**Quá khớp / dưới khớp.** Quá khớp: tốt trên phần train, kém trên phần kiểm định (Random Forest trên B chênh 12,66 điểm). Dưới khớp: kém ở cả hai (Gaussian NB trên B: train 77,44%, kiểm định 76,66%).

---

## 15. Hướng dẫn bảo vệ

### 15.1. Cách giảng viên chấm (tóm tắt `tieuchicham.docx`, Bài thi kết thúc)

- **Tiêu chí nhóm [N] 1–5:** hoàn thiện, quy trình đúng, chạy lại được, kết quả, báo cáo. Giảng viên hỏi nhanh từng người; **điểm cá nhân = MIN(điểm nhóm, mức hiểu của chính bạn)**.
- **Tiêu chí 3:** giảng viên **chạy lại trước buổi bảo vệ**. Không chạy được hoặc kết quả khác xa báo cáo thì tiêu chí 3 tối đa 0,25 và tiêu chí 4 tối đa 0,5.
- **Tiêu chí cá nhân [CN] 6–10:** trình bày và demo, giải thích phương pháp **kể cả phần của thành viên kia**, phân tích kết quả và hạn chế, trả lời phản biện, thực hành tại chỗ trên mã của nhóm.
- **Liêm chính:** báo cáo ghi phạm vi dùng AI ở Bảng B.1; mỗi người phải giải thích được mọi đoạn mã và nội dung đã nộp.

### 15.2. Kịch bản trình bày 10 phút

Phân vai theo bảng phân công; **mỗi người phải trả lời được toàn bộ**.

| Thời gian | Người | Nội dung | Điểm nhấn / số liệu nên nói |
|---|---|---|---|
| 0:00–1:00 | Minh | Bài toán, mục tiêu, chỉ số | 7 đầu vào → tên cây; KNN chính, Gaussian NB cơ sở; F1 macro vì B lệch lớp |
| 1:00–3:00 | Thịnh | Dữ liệu và khảo sát | A 2.200 mẫu, 22 lớp, tách rõ; B 9.940 mẫu, 18 cây chung với A, bán tổng hợp; cặp lớp giao nhau 4/231 so với 22/153 |
| 3:00–5:00 | Minh | Quy trình và quy tắc chọn | 5 fold, Pipeline, một cấu hình chung; 162 cấu hình, xét 72; quy tắc hai bước → k = 15 |
| 5:00–6:30 | Minh | Kết quả | Test 98,16% trên A, 80,67% trên B; hơn Gaussian NB 3,59 điểm trên B; Random Forest cao nhất trên B |
| 6:30–7:30 | Thịnh | Phân tích lỗi | rice → jute trên A; coconut, papaya → banana trên B; 91,82% lỗi nằm ở các cặp giao nhau |
| 7:30–8:15 | Minh | Đóng góp của tối ưu | +0,47 / +4,08 điểm, chủ yếu nhờ Manhattan và MinMaxScaler; k = 15 thu hẹp chênh lệch từ 7,91 xuống 4,05 |
| 8:15–10:00 | Thịnh | Demo và giới hạn | Kịch bản 12.3 bước 1, 3, 5; giới hạn: B bán tổng hợp, huyện mới còn 73,98%, mẫu test đã từng xem |

**Bản rút gọn 5 phút:** 0:00–0:45 bài toán (Minh) → 0:45–1:45 hai bộ dữ liệu (Thịnh) → 1:45–3:30 quy tắc chọn, bảng kết quả (Minh) → 3:30–5:00 demo bước 1 và 3, một câu về giới hạn (Thịnh).

### 15.3. Mẹo khi trả lời

- Trả lời theo khung: **kết luận → bằng chứng (số liệu, mục báo cáo) → giới hạn**. Ví dụ: "Trên B, KNN tốt hơn Gaussian NB (kết luận); F1 macro cao hơn 3,59 điểm trên tập test, tỷ lệ đúng 83,40% so với 78,22% với McNemar p < 0,001 (bằng chứng, mục 3.3.3); nhưng B là dữ liệu bán tổng hợp (giới hạn)."
- Không biết thì nói rõ phần đã kiểm chứng và phần chưa; **không bịa số liệu**.
- Luôn phân biệt **kiểm định chéo** (chọn cấu hình) và **test** (đối chiếu cuối); **số phiếu** khác **xác suất**.
- Khi giảng viên chỉ vào một hình: nói trục là gì, điểm nào cao nhất, thấp nhất, rút ra kết luận gì.

---

## 16. Câu hỏi vấn đáp thường gặp

<details>
<summary><b>1. Vì sao chọn KNN?</b></summary>

Đề tài nghiên cứu KNN. Bảy đầu vào đều là số, dữ liệu cỡ vài nghìn mẫu, và mỗi dự đoán giải thích được bằng các mẫu láng giềng cụ thể. Nhóm không khẳng định KNN tốt nhất (mục 2.3.1).
</details>

<details>
<summary><b>2. Random Forest tốt hơn trên B, sao vẫn dùng KNN?</b></summary>

KNN là đối tượng nghiên cứu, và demo cần chỉ ra căn cứ của từng gợi ý. Nếu chỉ ưu tiên độ chính xác, báo cáo ghi rõ nên chọn Random Forest: 89,33% so với 80,67% trên test B (mục 3.4.6).
</details>

<details>
<summary><b>3. KNN có vượt mô hình cơ sở không?</b></summary>

Trên B có: tỷ lệ đúng 83,40% so với 78,22% của Gaussian NB, McNemar p < 0,001, vẫn có ý nghĩa sau hiệu chỉnh; F1 macro cao hơn 3,59 điểm. Trên A không: thấp hơn 1,38 điểm, tương ứng 6 mẫu test; khác biệt mất ý nghĩa sau hiệu chỉnh Bonferroni.
</details>

<details>
<summary><b>4. Vì sao Gaussian NB rất tốt trên A nhưng kém trên B?</b></summary>

Trên A các lớp tách rõ nên trung bình và phương sai của từng lớp gần đủ để phân biệt. Trên B, lượng mưa trong từng lớp lệch phải (hệ số bất đối xứng trung bình 1,41, so với −0,01 trên A), trái với giả định phân bố chuẩn, và các lớp chồng lấn nhiều. Đây là giải thích theo cơ chế, chưa có thí nghiệm riêng (mục 3.6.1).
</details>

<details>
<summary><b>5. A có 22 cây, vì sao B chỉ có 18?</b></summary>

Nhóm giữ các cây có mặt trong cả hai bộ để hai thực nghiệm cùng đầu vào và cùng nhóm cây trồng. Hai bộ huấn luyện riêng nên không cần bằng số lớp. Nhóm đã thử thêm 4 cây rút ngẫu nhiên cho đủ 22 (arecanut, bajra, sesame, sunflower): cấu hình KNN được chọn và thứ hạng bốn mô hình không đổi, F1 test của KNN trên B là 77,98%.
</details>

<details>
<summary><b>6. Vì sao phải chuẩn hóa? Vì sao MinMaxScaler?</b></summary>

KNN cộng chênh lệch các đặc trưng, nên đặc trưng có số lớn lấn át. Trên B ở thang gốc, riêng lượng mưa chiếm khoảng 75% khoảng cách Manhattan. MinMaxScaler được chọn bằng kiểm định chéo: điểm cao nhất trên B là 78,53%, so với 77,13% của StandardScaler và 72,57% khi giữ thang gốc (Bảng 3.15).
</details>

<details>
<summary><b>7. k = 15 được chọn thế nào?</b></summary>

Theo quy tắc hai bước. Trong 72 cấu hình, ba cấu hình có điểm trung bình kém mức cao nhất không quá 0,1 điểm: k = 5 (88,03%), k = 11 (88,00%), k = 15 (88,02%). Trong ba cấu hình này, k = 15 có chênh lệch train–kiểm định nhỏ nhất: 2,22 điểm, so với 2,79 và 4,31 (mục 3.4.2).

**Nếu bị hỏi "tiêu chí này chỉ ưu tiên k lớn?":** Đúng, trong nhóm ba cấu hình đã ngang điểm. Chênh lệch nhỏ đi chủ yếu do phiếu tự bầu nhẹ hơn. Điểm kiểm định vẫn là điều kiện đầu tiên, nên k = 21 và k = 31 bị loại dù chênh lệch còn nhỏ hơn. Nhóm không kết luận k = 15 dự đoán tốt hơn k = 5.
</details>

<details>
<summary><b>8. k = 15 làm A giảm 0,56 điểm và độ lệch chuẩn trên B tăng, sao vẫn chọn?</b></summary>

So với k = 5, trung bình hai bộ gần như bằng nhau (88,02 và 88,03%), còn chênh lệch trên B giảm từ 7,91 xuống 4,05 điểm. Quy tắc áp dụng chung cho hai bộ, không chọn riêng cho từng bộ. Độ lệch chuẩn trên B tăng từ 1,26 lên 2,14% là đánh đổi có thật và báo cáo có nêu.
</details>

<details>
<summary><b>9. Ngưỡng 0,1 điểm lấy từ đâu? Đổi ngưỡng có đổi kết quả không?</b></summary>

Nhóm đặt mức này vì nhỏ hơn nhiều so với độ lệch chuẩn giữa các fold. Ngưỡng được đặt khi đã biết điểm của lưới, nên nhóm kiểm tra độ nhạy: mọi ngưỡng đã thử từ 0,05 đến 0,50 điểm đều cho k = 15; đến 0,7 điểm mới chuyển sang k = 21. Báo cáo nêu đây là một hạn chế.
</details>

<details>
<summary><b>10. KNN trên B có bị quá khớp không?</b></summary>

Chênh lệch 4,05 điểm phần lớn do phiếu tự bầu. Bỏ phiếu này, điểm train còn 78,43%, sát điểm kiểm định 78,53% (Bảng 3.16). Điểm train chỉ 82,58% cho thấy vấn đề chính của KNN trên B là các lớp chồng lấn.
</details>

<details>
<summary><b>11. Vì sao loại trọng số theo khoảng cách vì train 100%, mà Random Forest train 100% vẫn giữ?</b></summary>

Quy tắc chọn KNN cần so điểm train giữa các cấu hình; cấu hình luôn 100% thì bước này mất tác dụng. Nhóm chấp nhận mất 0,45 điểm. Random Forest là mô hình đối chiếu, chọn theo điểm kiểm định cao nhất, và báo cáo nêu rõ mô hình này ghi nhớ mẫu train.
</details>

<details>
<summary><b>12. Vì sao dùng một cấu hình chung cho hai bộ?</b></summary>

Để xem một cấu hình có dùng được trên cả bộ dễ và bộ khó, và để so sánh hai bộ trong cùng điều kiện. Cái giá: có mô hình không đạt điểm cao nhất trên từng bộ, ví dụ Decision Tree trên A giảm từ 98,75% xuống 97,85% ở kiểm định chéo vì dùng độ sâu 10.
</details>

<details>
<summary><b>13. Vì sao không chọn mô hình theo điểm test?</b></summary>

Chọn theo test thì điểm test thiên về lạc quan. Nhóm chọn bằng kiểm định chéo, ghi `selection.json` trước khi đánh giá test, và notebook chặn huấn luyện lại sau đó.
</details>

<details>
<summary><b>14. Điểm test có đáng tin hoàn toàn không?</b></summary>

Có hai giới hạn. Các mẫu đã được xem trong quá trình phát triển nên điểm test có thể cao hơn hiệu quả thực. Trên B, mọi mẫu test đều có mẫu cùng cây, huyện, mùa vụ trong tập train; khi chia theo huyện, F1 của KNN còn 73,98% (mục 3.3.4).
</details>

<details>
<summary><b>15. B là dữ liệu bán tổng hợp, kết quả có ý nghĩa gì?</b></summary>

Kết quả là bằng chứng về phương pháp: cách KNN và ba mô hình khác xử lý các lớp chồng lấn và lệch mẫu. Muốn dùng để tư vấn thật cần dữ liệu đo tại thực địa.
</details>

<details>
<summary><b>16. Vì sao không gộp A và B?</b></summary>

Cùng tên cây nhưng hai nguồn ghi điều kiện khác nhau: trung vị lượng mưa của rice là 233,4 mm ở A và 643,9 mm ở B. Gộp lại sẽ trộn hai cách ghi số liệu (mục 2.2.2, 3.2.3).
</details>

<details>
<summary><b>17. Vì sao giữ các giá trị bị IQR gắn cờ là ngoại lai?</b></summary>

Trên A, 160 giá trị K bị gắn cờ đều thuộc apple và grapes, là đặc điểm giúp nhận ra hai lớp này. Trên B, 818 giá trị lượng mưa bị gắn cờ đều thuộc mùa mưa Kharif. IQR chỉ cho biết "hiếm", không chứng minh đo sai (mục 3.2.4).
</details>

<details>
<summary><b>18. Vì sao đặt bộ chuẩn hóa trong Pipeline?</b></summary>

Nếu tính min/max trên toàn bộ tập train trước khi chia fold, thông tin của phần kiểm định lọt vào bước học. Pipeline tính lại min/max trên phần train của từng fold.
</details>

<details>
<summary><b>19. Chọn đặc trưng có giúp không?</b></summary>

Chỉ giúp cấu hình ban đầu trên B (+1,44 điểm). Với cấu hình tối ưu, bỏ 2 đặc trưng làm giảm 0,37 điểm trên A và 1,56 điểm trên B, nên mô hình giữ đủ 7 đặc trưng (Bảng 3.18).
</details>

<details>
<summary><b>20. Mutual information khác tương quan Pearson thế nào?</b></summary>

Pearson đo liên hệ tuyến tính giữa hai biến số. Nhãn cây trồng là biến danh nghĩa nên không tính Pearson với nhãn được. MI đo mức phụ thuộc với nhãn, kể cả phi tuyến.
</details>

<details>
<summary><b>21. Đường cong học tập cho biết gì?</b></summary>

Trên B, F1 kiểm định tăng từ 70,86% (1.590 mẫu) lên 78,53% (6.362 mẫu) và vẫn đang tăng, nên thêm dữ liệu còn giúp. Nhưng điểm train ở mức đầy đủ chỉ 82,58%, nên cần thêm đặc trưng như loại đất, mùa vụ để tách các lớp chồng lấn.
</details>

<details>
<summary><b>22. KNN hay nhầm cây nào, vì sao?</b></summary>

Trên A: rice thành jute (3 mẫu), hai lớp có N, P, K gần trùng nhau, lượng mưa chỉ tách được một phần. Trên B: coconut và papaya thành banana (44 và 38 mẫu), nhất là khi K từ 150 trở lên, vùng mà ba lớp giao nhau. KNN cộng chênh lệch của 7 đặc trưng với trọng số như nhau nên khó tách ở vùng này.
</details>

<details>
<summary><b>23. Brute, KD-Tree, Ball-Tree khác nhau ra sao?</b></summary>

Brute tính khoảng cách tới mọi mẫu. KD-Tree và Ball-Tree dựng cây để bỏ qua vùng xa. Ba cách cho cùng nhãn dự đoán, chỉ khác tốc độ; KD-Tree nhanh nhất trên cả hai bộ nên được dùng.
</details>

<details>
<summary><b>24. Kết quả có tái lập được không?</b></summary>

Có. Seed 42, `n_jobs = 1`, phiên bản thư viện ghi trong `config.json`. Khi tính lại độc lập theo cách chia đã lưu, mọi chỉ số kiểm định chéo và test đều trùng khớp; chỉ thời gian đo thay đổi (mục 3.1.2).
</details>

<details>
<summary><b>25. Kết quả so với nghiên cứu khác?</b></summary>

Trên bộ A, Accuracy của KNN là 98,18%, nằm giữa hai mức 97,72% và 98,41% (trước và sau tinh chỉnh) của Mancer và cộng sự. Cách chia và lưới tham số khác nhau nên chỉ so tương đối (Bảng 3.10).
</details>

<details>
<summary><b>26. Nếu dữ liệu có giá trị thiếu thì làm gì?</b></summary>

Dữ liệu hiện không thiếu ô nào. Nếu có: đặt `SimpleImputer` **trong Pipeline**, trước bộ chuẩn hóa, để chỉ học từ phần train của từng fold. Xem đoạn mã S7 ở mục 17.
</details>

<details>
<summary><b>27. Nhóm sẽ phát triển tiếp thế nào?</b></summary>

Thu thập dữ liệu thực địa phù hợp Việt Nam và đánh giá trên tập test mới; thêm loại đất, mùa vụ; học trọng số đặc trưng cho KNN; kiểm định chéo lồng nhau và lặp với nhiều seed.
</details>

<details>
<summary><b>28. Nhóm dùng AI thế nào?</b></summary>

Trả lời theo Bảng B.1 của báo cáo và [mục 22](#22-sử-dụng-ai), nói đúng phần AI đã làm và phần nhóm quyết định.
</details>

---

## 17. Luyện thực hành tại chỗ

Giảng viên có thể yêu cầu trong 10–15 phút: đổi một siêu tham số, thêm một chỉ số, thay thuật toán, đổi khoảng tìm kiếm, vẽ đường cong kiểm định, thống kê hoặc vẽ lại một đặc trưng, đổi cách điền khuyết.

**Chuẩn bị:** tạo notebook mới `thuc_hanh.ipynb` **trong thư mục dự án**, chọn kernel `.venv`. Các đoạn mã dưới đây **không cần chạy lại `crop.ipynb`** và **không ghi gì vào `outputs/`**: chúng dựng lại đúng tập train/test và 5 fold từ tệp đã lưu.

> **Đã kiểm chứng (23/12/2026):** cả S0–S10 chạy không lỗi trên hai bộ bằng Python 3.12 và đúng phiên bản trong `requirements.txt`. S1 cho lại đúng 97,50 ± 0,95 và 78,53 ± 2,14; S9 cho đúng 432/440 và 1.658/1.988. Đoạn lâu nhất (S3, S5 trên B) mất khoảng 15–20 giây.

### S0. Khởi tạo (chạy đầu tiên)

```python
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path.cwd()          # notebook phải mở trong thư mục dự án
BO = "b"                   # "a" hoặc "b"
RUN = ROOT / "outputs" / f"crop_{BO}_09"

FEATURES = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
TARGET = "label"
SEED = 42
SCORING = {"accuracy": "accuracy", "f1_macro": "f1_macro"}

data = pd.read_csv(RUN / "dataset_used.csv")              # chỉ số dòng = sample_id
split = json.loads((RUN / "split.json").read_text(encoding="utf-8"))
train = data.loc[split["train_sample_ids"]]
test = data.loc[split["test_sample_ids"]]
X_train, y_train = train[FEATURES], train[TARGET]
X_test, y_test = test[FEATURES], test[TARGET]

# Dựng lại đúng 5 fold của notebook (theo vị trí trong X_train)
pos = {sid: i for i, sid in enumerate(X_train.index)}
cv_splits = []
for val_ids in split["cv_validation_sample_ids"]:
    val = np.array([pos[s] for s in val_ids])
    fit = np.setdiff1d(np.arange(len(X_train)), val)
    cv_splits.append((fit, val))

print("Train:", X_train.shape, "| Test:", X_test.shape)
print("Fold (train, kiểm định):", [(len(f), len(v)) for f, v in cv_splits])
```

Kết quả đúng: A → `(1760, 7)`, `(440, 7)`, mỗi fold `(1408, 352)`; B → `(7952, 7)`, `(1988, 7)`, mỗi fold khoảng `(6362, 1590)`.

### S1. Đổi siêu tham số KNN và chạy kiểm định chéo

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import cross_validate

model = Pipeline([
    ("scale", MinMaxScaler()),            # thử StandardScaler() hoặc "passthrough"
    ("knn", KNeighborsClassifier(n_neighbors=15, metric="manhattan", weights="uniform")),
])
r = cross_validate(model, X_train, y_train, cv=cv_splits, scoring=SCORING, return_train_score=True)
print(f"F1 kiểm định : {100*r['test_f1_macro'].mean():.2f} ± {100*r['test_f1_macro'].std():.2f}")
print(f"Accuracy     : {100*r['test_accuracy'].mean():.2f} ± {100*r['test_accuracy'].std():.2f}")
print(f"F1 phần train: {100*r['train_f1_macro'].mean():.2f}")
```

Để nguyên cấu hình trên, kết quả phải là **97,50 ± 0,95** (A) hoặc **78,53 ± 2,14** (B). Sau đó đổi `n_neighbors`, `metric` hoặc bộ chuẩn hóa theo yêu cầu. Khi đọc kết quả: chênh lệch nhỏ hơn độ lệch chuẩn thì chưa đủ căn cứ để nói tốt hơn.

### S2. Thêm chỉ số đánh giá

```python
scoring2 = {
    "accuracy": "accuracy", "f1_macro": "f1_macro", "f1_weighted": "f1_weighted",
    "balanced_accuracy": "balanced_accuracy",
    "precision_macro": "precision_macro", "recall_macro": "recall_macro",
}
r = cross_validate(model, X_train, y_train, cv=cv_splits, scoring=scoring2)
for name in scoring2:
    s = 100 * r[f"test_{name}"]
    print(f"{name:18s} {s.mean():.2f} ± {s.std():.2f}")
```

`balanced_accuracy` là trung bình recall các lớp, hữu ích khi lệch lớp; `f1_weighted` lấy trọng số theo số mẫu lớp.

### S3. Thay thuật toán

```python
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import ExtraTreesClassifier

models = {
    "LogisticRegression": Pipeline([("scale", StandardScaler()),
                                    ("model", LogisticRegression(max_iter=2000))]),
    "SVC (RBF)": Pipeline([("scale", StandardScaler()), ("model", SVC())]),
    "ExtraTrees": ExtraTreesClassifier(n_estimators=200, random_state=SEED, n_jobs=1),
}
for name, m in models.items():
    r = cross_validate(m, X_train, y_train, cv=cv_splits, scoring=SCORING)
    print(f"{name:20s} F1 kiểm định {100*r['test_f1_macro'].mean():.2f} ± {100*r['test_f1_macro'].std():.2f}")
```

Kết quả tham khảo (A / B): Logistic Regression 96,87 / 72,32; SVC 98,00 / 77,68; Extra Trees 99,20 / 85,17.

Mô hình dựa trên khoảng cách hoặc hệ số (Logistic Regression, SVC) cần chuẩn hóa trong Pipeline; mô hình cây thì không.

### S4. Đổi khoảng tìm kiếm siêu tham số (GridSearchCV)

```python
from sklearn.model_selection import GridSearchCV

pipe = Pipeline([("scale", MinMaxScaler()), ("knn", KNeighborsClassifier(algorithm="kd_tree"))])
grid = {
    "knn__n_neighbors": [10, 13, 15, 17, 20],
    "knn__weights": ["uniform", "distance"],
    "knn__metric": ["euclidean", "manhattan"],
}
gs = GridSearchCV(pipe, grid, scoring=SCORING, refit="f1_macro", cv=cv_splits, n_jobs=1)
gs.fit(X_train, y_train)
print("Điểm cao nhất:", gs.best_params_, f"F1 kiểm định = {100*gs.best_score_:.2f}")
res = pd.DataFrame(gs.cv_results_)[["params", "mean_test_f1_macro", "std_test_f1_macro", "rank_test_f1_macro"]]
res.sort_values("rank_test_f1_macro").head(10)
```

Nguyên tắc cần nói: chỉ dùng kiểm định chéo trên tập train để chọn, **không** dùng tập test. Đoạn này chọn riêng cho một bộ và lấy điểm cao nhất; quy trình của báo cáo lấy trung bình hai bộ rồi áp dụng quy tắc hai bước (S10).

**Nếu thầy hỏi "sao không chọn cấu hình này?":** S4 ra điểm cao nhất là k = 13, trọng số theo khoảng cách trên A (98,00%) và k = 20, trọng số theo khoảng cách trên B (79,08%), nhỉnh hơn cấu hình của báo cáo khoảng 0,5 điểm. Lý do: kiểu trọng số này luôn cho điểm train 100% nên bị loại từ trước (câu 11), và mỗi bộ ra một k khác nhau trong khi nhóm cần một cấu hình chung (câu 12).

### S5. Vẽ đường cong kiểm định theo k

```python
from sklearn.model_selection import validation_curve

ks = [1, 3, 5, 7, 9, 11, 15, 21, 31]
pipe = Pipeline([("scale", MinMaxScaler()), ("knn", KNeighborsClassifier(metric="manhattan"))])
tr, va = validation_curve(pipe, X_train, y_train, param_name="knn__n_neighbors",
                          param_range=ks, cv=cv_splits, scoring="f1_macro")
tr, va = 100 * tr, 100 * va
plt.errorbar(ks, va.mean(axis=1), yerr=va.std(axis=1), marker="o", capsize=3, label="Phần kiểm định (± SD)")
plt.plot(ks, tr.mean(axis=1), marker="s", label="Phần train")
plt.xlabel("Số láng giềng k"); plt.ylabel("F1 macro (%)")
plt.title(f"F1 macro theo k – bộ {BO.upper()}"); plt.legend(); plt.grid(alpha=.3); plt.show()
```

Đọc hình: k = 1 có điểm train 100% vì mỗi mẫu tự bầu cho mình; k tăng thì hai đường sát lại; k quá lớn thì điểm kiểm định giảm.

### S6. Thống kê và vẽ lại một đặc trưng

```python
f = "rainfall"                      # đổi tên đặc trưng theo yêu cầu
print(X_train[f].describe().round(3))
print("Trung vị:", round(X_train[f].median(), 3))

X_train[f].plot.hist(bins=30, edgecolor="white")
plt.xlabel(f); plt.ylabel("Số mẫu"); plt.title(f"Phân bố {f} trên tập train {BO.upper()}"); plt.show()

train.boxplot(column=f, by=TARGET, rot=90, figsize=(12, 4))
plt.suptitle(""); plt.title(f"{f} theo nhãn"); plt.ylabel(f); plt.show()
```

### S7. Đổi phương pháp điền khuyết (giả lập dữ liệu thiếu)

```python
from sklearn.impute import SimpleImputer

rng = np.random.default_rng(SEED)
X_miss = X_train.mask(rng.random(X_train.shape) < 0.05)     # xóa ngẫu nhiên 5% ô
print("Số ô thiếu giả lập:", int(X_miss.isna().sum().sum()))

for strategy in ["mean", "median", "most_frequent"]:
    pipe = Pipeline([
        ("impute", SimpleImputer(strategy=strategy)),           # fit theo từng fold → không rò rỉ
        ("scale", MinMaxScaler()),
        ("knn", KNeighborsClassifier(n_neighbors=15, metric="manhattan")),
    ])
    r = cross_validate(pipe, X_miss, y_train, cv=cv_splits, scoring="f1_macro")
    print(f"{strategy:14s} F1 kiểm định {100*r['test_score'].mean():.2f} ± {100*r['test_score'].std():.2f}")
```

Dữ liệu thật không thiếu ô nào; đoạn này minh họa cách đặt bước điền khuyết đúng chỗ.

### S8. Xem láng giềng của một mẫu test (dùng mô hình đã lưu)

```python
import joblib

pipe = joblib.load(RUN / "knn_crop.joblib")["pipeline"]
i = 0                                   # đổi chỉ số mẫu test
x = X_test.iloc[[i]]
print("Nhãn thật:", y_test.iloc[i], "| Dự đoán:", pipe.predict(x)[0])

z = pipe[:-1].transform(x)              # mọi bước trước KNN
dist, idx = pipe[-1].kneighbors(z)
lang_gieng = X_train.iloc[idx[0]].assign(label=y_train.iloc[idx[0]].values, khoang_cach=dist[0])
print(lang_gieng["label"].value_counts())   # số phiếu mỗi cây
lang_gieng
```

Với `i = 0`: trên A, mẫu rice được 8 phiếu rice, 7 phiếu jute (đúng sát nút); trên B, mẫu mungbean bị đoán thành blackgram với 10/15 phiếu. Hai ví dụ này minh họa đúng các cặp hay nhầm.

### S9. Báo cáo theo lớp và ma trận nhầm lẫn của mô hình đã lưu

```python
import joblib
from sklearn.metrics import classification_report, ConfusionMatrixDisplay

pipe = joblib.load(RUN / "knn_crop.joblib")["pipeline"]
pred = pipe.predict(X_test)
print(classification_report(y_test, pred, digits=4, zero_division=0))
print("Số mẫu đúng:", int((pred == y_test.values).sum()), "/", len(y_test))
ConfusionMatrixDisplay.from_predictions(y_test, pred, xticks_rotation=90, colorbar=False)
plt.gcf().set_size_inches(9, 9); plt.show()
```

Kết quả đúng: A 432/440, B 1658/1988.

### S10. Tự áp dụng quy tắc chọn k = 15 (không huấn luyện)

```python
luoi = pd.read_csv(RUN / "KNN_cau_hinh_chung.csv")       # 162 cấu hình, điểm trên A, trên B và trung bình
xet = luoi[luoi["duoc_xet"]]                             # bỏ phiếu đồng đều, k > 1
print("Được xét:", len(xet), "/", len(luoi))

NGUONG = 0.001                                           # 0,1 điểm phần trăm; thử đổi 0.0005, 0.005
cao_nhat = xet["cv_f1_trung_binh"].max()
gan_bang = xet[xet["cv_f1_trung_binh"] >= cao_nhat - NGUONG]
print(gan_bang[["cau_hinh", "cv_f1_trung_binh", "chenh_trung_binh"]].to_string(index=False))
print("Chọn:", gan_bang.loc[gan_bang["chenh_trung_binh"].idxmin(), "cau_hinh"])
```

Kết quả đúng: 72/162 cấu hình được xét, 3 cấu hình gần bằng nhau, chọn k = 15, Manhattan, MinMaxScaler.

**Lỗi hay gặp:** `FileNotFoundError` → notebook không mở trong thư mục dự án (sửa `ROOT`); `NameError` → chưa chạy S0 hoặc S1; tên tham số trong Pipeline phải có tiền tố bước (`knn__n_neighbors`, không phải `n_neighbors`).

---

## 18. Giới hạn và hướng phát triển

**Giới hạn** (báo cáo mục 3.6.2):
- B là dữ liệu bán tổng hợp. Mọi mẫu test của B có mẫu cùng cây, huyện, mùa vụ trong tập train; chia theo huyện thì F1 macro của KNN còn 73,98%.
- A thiếu địa điểm, thời điểm, đơn vị đo N/P/K; B chỉ mô tả bang Karnataka. Chưa suy ra được cho điều kiện Việt Nam.
- Các mẫu của A và B đã được xem trong quá trình phát triển, nên điểm test có thể cao hơn hiệu quả thực.
- Ngưỡng 0,1 điểm của quy tắc chọn được đặt khi đã biết điểm của lưới; các ngưỡng đã thử từ 0,05 đến 0,50 cho cùng lựa chọn.
- Mức tăng 0,47 và 4,08 điểm được đo trên chính các fold dùng để chọn, nên là ước lượng lạc quan.
- Chỉ dùng một seed (42). Kiểm định McNemar mới làm giữa KNN và ba mô hình còn lại.
- Điểm top-3 là tỷ lệ phiếu, chưa hiệu chỉnh thành xác suất.

**Hướng phát triển:** thu thập dữ liệu thực địa có địa điểm, mùa vụ, đơn vị đo và đánh giá trên tập test mới; đưa thêm loại đất, mùa vụ; học trọng số đặc trưng cho khoảng cách KNN; kiểm định chéo lồng nhau, lặp với nhiều seed; hiệu chỉnh điểm thành xác suất; đối chiếu với chuyên gia nông nghiệp.

---

## 19. Phân công

| Thành viên | Nhiệm vụ |
|---|---|
| Nguyễn Quang Minh | Xác định bài toán, mục tiêu và chỉ số đánh giá; xây dựng Pipeline KNN, các mô hình so sánh và kiểm định chéo; tối ưu KNN (cấu hình, chọn đặc trưng, đường cong học tập) |
| Nông Hữu Thịnh | Thu thập, kiểm tra và khảo sát dữ liệu; phân tích ma trận nhầm lẫn và lỗi theo lớp; xây dựng chương trình minh họa |
| Cả hai | Tìm hiểu cơ sở lý thuyết; viết báo cáo |

Bảng chi tiết ở phần "Phân công nhiệm vụ" của báo cáo (tr. v–vi).

---

## 20. Checklist trước buổi bảo vệ

**Báo cáo**
- [ ] Cập nhật dòng Codex ở Bảng B.1 (tr. 70), xuất lại PDF rồi in.
- [ ] Hai thành viên ký cột "Chữ ký" ở bảng phân công.
- [ ] Mỗi người đọc hết báo cáo ít nhất một lần.

**Bản nộp để giảng viên chạy lại**
- [ ] Có đủ `README.md`, `requirements.txt`, `crop.ipynb`, `app.py`, `demo_core.py`, `.streamlit/`.
- [ ] Có `data/crop_data1.csv`, `data/karnataka_crop_dataset_V2.csv`, `data/README.md`.
- [ ] Có `outputs/crop_a_09`, `outputs/crop_b_09` (demo cần hai thư mục này).

**Máy trình diễn**
- [ ] `.venv` ở thư mục dự án đã cài đủ thư viện theo mục 11.1 (máy của Minh: xong 24/12/2026).
- [ ] Chạy thử demo, đi hết kịch bản 12.3; chụp màn hình dự phòng.
- [ ] Mở sẵn `crop.ipynb` (đã có output) và `thuc_hanh.ipynb` đã chạy S0.
- [ ] Mỗi người tự gõ và chạy S1–S10 ít nhất một lần.
- [ ] Sạc máy, tắt cập nhật Windows. Demo và notebook chạy được khi không có mạng (riêng font chữ của demo tải từ mạng).

**Kiến thức (mỗi người)**
- [ ] Đọc mục 1, 8, 9, 14, 16.
- [ ] Thuộc sáu con số ở mục 1 và giải thích được quy tắc chọn k = 15.
- [ ] Giải thích được phần của thành viên còn lại.
- [ ] Tập trình bày theo kịch bản 15.2, bấm giờ.

---

## 21. Thuật ngữ

| Thuật ngữ | Nghĩa |
|---|---|
| Baseline (mô hình cơ sở) | Mô hình đơn giản làm mốc so sánh, ở đây là Gaussian NB |
| Kiểm định chéo (CV) | Chia tập train thành 5 phần; lần lượt học trên 4, kiểm định trên 1 |
| Fold | Một lượt chia trong kiểm định chéo, gồm phần train và phần kiểm định |
| Tập test | 20% dữ liệu giữ riêng, chỉ dùng để đối chiếu cuối |
| Pipeline | Chuỗi bước biến đổi và mô hình, fit cùng nhau trong từng fold |
| Siêu tham số | Giá trị chọn trước khi học, ví dụ k; khác với tham số học từ dữ liệu |
| GridSearchCV | Thử mọi tổ hợp siêu tham số bằng kiểm định chéo |
| Điểm phần trăm | Hiệu của hai tỷ lệ phần trăm: từ 77,08% lên 80,67% là tăng 3,59 điểm |
| Phiếu tự bầu | Phiếu mỗi mẫu train tự cho mình khi chấm lại phần train |
| Mutual information (MI) | Mức thông tin một đặc trưng cung cấp về nhãn |
| Đường cong học tập | Điểm mô hình theo số mẫu train |
| Đường cong kiểm định | Điểm mô hình theo giá trị một siêu tham số |
| Rò rỉ dữ liệu | Thông tin phần kiểm định hoặc tập test lọt vào bước học |
| Quá khớp / dưới khớp | Tốt trên phần train, kém trên dữ liệu mới / kém ở cả hai |
| McNemar, Bonferroni | Kiểm định so hai mô hình trên cùng tập test / hiệu chỉnh khi so nhiều cặp |
| Dữ liệu bán tổng hợp | Dữ liệu sinh ra một phần dựa trên thông tin thực, không đo trực tiếp toàn bộ |
| SD | Độ lệch chuẩn giữa 5 fold |

Danh mục từ viết tắt đầy đủ ở đầu báo cáo (tr. vii).

---

## 22. Sử dụng AI

Khai báo đầy đủ ở **Phụ lục B, Bảng B.1** của báo cáo. Tóm tắt:

| Công cụ | Phạm vi sử dụng |
|---|---|
| Claude (Anthropic) | Viết và sửa mã notebook, ứng dụng minh họa theo yêu cầu của nhóm; chạy notebook theo cấu hình và quy tắc do nhóm chốt; tính lại chỉ số để đối chiếu; vẽ biểu đồ; soạn nháp, biên tập báo cáo và tài liệu này |
| Codex (OpenAI) | Rà soát, biên tập câu văn và đề mục; đối chiếu số liệu, kiểm tra bản in |

**Phần nhóm quyết định:** bài toán, phương pháp chính và các mô hình so sánh; hai bộ dữ liệu và 18 cây của B; dùng một cấu hình chung; quy tắc chọn KNN; giữ hay bỏ từng đoạn mã và văn bản. Nhóm chịu trách nhiệm về toàn bộ nội dung và giải thích được mã đã nộp.
