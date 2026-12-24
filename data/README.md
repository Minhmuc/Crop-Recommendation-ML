# Dữ liệu

Từ lần chạy 09, dự án dùng `crop_data1.csv` (bộ A) và `karnataka_crop_dataset_V2.csv` (bộ B). Tệp `crop_data2.csv` là bộ B cũ của lần chạy 02, giữ lại để đối chiếu.

| Tệp | Dataset | Số dòng | Số lớp | SHA-256 |
|---|---|---|---|---|
| `crop_data1.csv` | A | 2.200 | 22 | `54a5a6e5408668e668667efc50de2fc867c1b875e0431b4f54dd331b0a109a4e` |
| `karnataka_crop_dataset_V2.csv` | B | 21.960; notebook giữ 9.940 dòng | 39; giữ 18 cây có trong A | `d20a04ac104348a9afbfe5d507d9225ece1d37ebbba229583e6e09a90edd0004` |
| `crop_data2.csv` | B cũ | 1.796 (1.693 sau loại 103 dòng trùng) | 19 | `20692cec87e697041ab37693a4216e1891a05f181eb10d7b34ccb10212a71b1a` |

Nguồn bộ B: [Karnataka Crop Dataset](https://www.kaggle.com/datasets/rmeghaganesh/karnataka-crop-dataset-for-ml-models), R Megha Ganesh, giấy phép CC BY-SA 4.0, tải ngày 23/12/2026. Tác giả mô tả đây là dữ liệu bán tổng hợp cho bang Karnataka, Ấn Độ. Tệp có thêm bốn cột loại đất, mùa, huyện, vùng; mô hình không dùng bốn cột này. Cột huyện chỉ dùng cho phần kiểm định theo huyện.

Nguồn bộ A và bộ B cũ: [KRUTHIKTR/Crop-Recommendation-System-Using-Machine-Learning, thư mục Datasets](https://github.com/KRUTHIKTR/Crop-Recommendation-System-Using-Machine-Learning/tree/main/Datasets), giấy phép MIT của kho, tải ngày 27/10/2026, đối chiếu SHA-256 ngày 08/11/2026. Mô tả bộ A được đối chiếu thêm với [Crop Recommendation Dataset trên Kaggle](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset).

Notebook kiểm tra SHA-256 khi tổng hợp kết quả; nếu tệp bị thay đổi, các ô đối chiếu sẽ báo lỗi. Không tự tạo hoặc sửa dữ liệu.

Mô hình dùng đúng 8 cột sau của mỗi bộ:

```text
N,P,K,temperature,humidity,ph,rainfall,label
```

| Cột | Ý nghĩa và lưu ý |
|---|---|
| N, P, K | Hàm lượng nitơ, phospho, kali. Bộ A ghi là tỷ lệ, chưa rõ đơn vị; notebook của tác giả bộ B chỉ ghi kg/ha cho N, chưa ghi rõ P và K |
| temperature | Nhiệt độ, độ C |
| humidity | Độ ẩm tương đối, %; không mặc định là độ ẩm đất |
| ph | pH đất, thang 0–14 |
| rainfall | Lượng mưa, mm. Bộ A chưa rõ kỳ tích lũy; bộ B theo mùa |
| label | Nhãn cây trồng, giữ nguyên tên tiếng Anh trong từng tệp |

Bộ A và Karnataka không có đầu vào nào trùng nhau. Hai bộ được thực nghiệm riêng, không gộp. Không bộ nào đại diện cho điều kiện Việt Nam.
