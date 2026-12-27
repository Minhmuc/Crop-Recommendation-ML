# Đưa demo lên web

- **Cập nhật:** 28/12/2026 (Claude Code). **AI giữ:** chưa ai.
- **Mục tiêu:** ứng dụng Streamlit `app.py` chạy trên một địa chỉ web công khai, miễn phí, trước buổi thi 28/12/2026. Bản chạy trên máy vẫn là phương án dự phòng khi thi.

## Hiện trạng
- `app.py` (giao diện) và `demo_core.py` (xử lý) chạy đúng trên máy bằng `.venv`: `streamlit run app.py`. Python 3.12.10, `streamlit==1.58.0`.
- Ứng dụng chỉ nạp kết quả đã lưu, không huấn luyện lại. Mỗi thư mục `outputs/crop_a_09`, `outputs/crop_b_09` cần đúng năm tệp: `knn_crop.joblib` (240 KB và 1,1 MB), `split.json`, `dataset_used.csv`, `test_predictions.csv`, `comparison.csv`. Giao diện dùng thêm `.streamlit/config.toml`.
- Ứng dụng không đọc khóa hay biến môi trường nào.

## Cần xử lý
- Hai thư mục `outputs/crop_*_09` và bản mới của `app.py`, `demo_core.py`, `requirements.txt` chưa có trên GitHub. Dịch vụ web lấy mã từ GitHub nên phải có trước. **Người dùng tự commit và push**; AI chỉ liệt kê tệp cần đưa lên.
- Cả hai thư mục nặng khoảng 79 MB, phần lớn là `RandomForest_search.joblib` (bộ B 60,6 MB). Demo không dùng các tệp `*_search.joblib`.
- `requirements.txt` gồm cả JupyterLab, matplotlib, seaborn. Cân nhắc danh sách gói riêng cho web, giữ đúng phiên bản `scikit-learn==1.7.2`, `numpy==2.2.6`, `joblib==1.5.2` để nạp được mô hình.
- Chọn dịch vụ (Streamlit Community Cloud, Render…): tra giới hạn bộ nhớ, chế độ ngủ và phiên bản Python hiện hành trước khi chốt. Tạo tài khoản và cấp quyền GitHub do người dùng làm.

## Không làm
- Không sửa báo cáo `baocaoML-v1`, không huấn luyện lại, không ghi đè `outputs/`.

## Xong khi
- Mở được địa chỉ web trên điện thoại, chọn được bộ A và B, "Mẫu ví dụ" trên B ra Ngô 8/15 và Lúa 7/15 như Hình 3.13 của báo cáo.

## Lịch sử
- 24/12/2026, Claude Code: lập tệp này, chưa làm gì với demo.
- 24/12/2026, Claude Code: chọn Streamlit Community Cloud, hướng dẫn người dùng tự đưa lên. Tệp cần có trên GitHub: `app.py`, `demo_core.py`, `requirements.txt`, `.streamlit/config.toml`, `outputs/crop_a_09`, `outputs/crop_b_09` (trừ `*_search.joblib`). Python 3.12.
  - Đã kiểm: bản sao chỉ có các tệp tối thiểu (2,6 MB) mở không lỗi, tốn khoảng 184 MB RAM; "Mẫu ví dụ" ra 11/15 và 4/15 trên A, 8/15 và 7/15 trên B; bảy gói chính (không tính Jupyter, matplotlib, seaborn) có bản cài cho Linux.
  - Chưa kiểm: cài đủ `requirements.txt` trên máy chủ thật. Nếu lỗi ở Jupyter thì tách danh sách gói riêng cho web.
  - Tài liệu Streamlit: ứng dụng ngủ sau 12 giờ không có người vào, RAM từ 690 MB đến 2,7 GB (số tháng 2/2024).
- 24/12/2026, Claude Code: người dùng đã đưa demo lên Streamlit Community Cloud. Sửa giao diện theo góp ý: mở trang thì ô nhập để trống, thêm nút **Gợi ý cây trồng** để chạy mô hình, hàng 15 phiếu, khung so với mẫu train của cây đứng đầu, tab danh sách cây; điện thoại giữ đúng thứ tự ô nhập. Mô hình và số liệu không đổi.
  - Đã kiểm: sáu trường hợp ở Bảng 3.22 của báo cáo cho cùng kết quả, máy tính và điện thoại không tràn ngang.
  - Khác báo cáo: các nút lấy mẫu chỉ điền số, cần bấm thêm **Gợi ý cây trồng**. Không sửa báo cáo vì đã chốt in.
  - Bản trước: `backups/demo_giao_dien_20261224/`. Người dùng đã đẩy lên GitHub (`11bda01`). Chưa kiểm: bản đang chạy trên web.
- 28/12/2026, Claude Code: chạy tự động kịch bản demo trên mã ở commit `de4a756` (trùng GitHub), hai bộ, đủ bốn mô hình.
  - Đã kiểm: không lỗi; mẫu ví dụ ra Đay 11/15, Lúa 4/15 trên A và Ngô 8/15, Lúa 7/15 trên B; để ô trống báo thiếu; mưa 900 mm trên A có cảnh báo; mỗi lần bấm dưới 1 giây. RAM đỉnh 348 MB (nạp ba mô hình so sánh của bộ B).
  - Chưa kiểm: trang đã đăng (repo không ghi địa chỉ web). Nếu báo lỗi `load_model` thì vào Manage app, chọn Reboot app.
- 28/12/2026, Claude Code: viết lại mục **Mỗi mô hình dựa vào đâu?** theo duyệt của người dùng: mỗi tab nêu vì sao chọn cây hạng 1 cho mẫu đang xét (`nb_reasons`, `tree_reasons`, `why_differ`, `basis` trong `app.py`). Mỗi cây giữ một màu ở mọi tab. `demo_core.py`, mô hình và các tab khác không đổi; `tree_path` trong `demo_core.py` không còn được gọi. Đã sửa `README.md` mục 12.2 và `docs/on-tap` mục 9.
  - Đã kiểm: 800 mẫu (400 mỗi bộ), phần đóng góp của Gaussian NB cộng lại đúng bằng chênh lệch log điểm hai cây, đường đi và kết quả trả lời ngược của Decision Tree khớp mô hình; phiếu Random Forest khớp 200 cây quyết định trên toàn bộ tập test; kịch bản 12.3 không lỗi; xem ở 1280 px và điện thoại.
  - Bản trước: `backups/demo_can_cu_20261228/`. Chưa đăng lên web.
