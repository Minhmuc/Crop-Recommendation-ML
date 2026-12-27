# Hướng dẫn cho AI làm việc trong repo này (Codex, Claude Code)

Đồ án môn Học máy, nhóm 08, ICTU: khuyến nghị cây trồng từ 7 chỉ số đất và khí hậu bằng KNN. Thi kết thúc học phần **28/12/2026**. Trả lời bằng tiếng Việt, giải thích dễ hiểu cho người mới học.

**Đầu phiên:** đọc [docs/ban-giao/README.md](docs/ban-giao/README.md), rồi tệp của việc đang mở. Khi xong hoặc dừng: cập nhật tệp đó.

## Tệp hiện hành và tệp cũ
- Hiện hành: `README.md` (gốc, tài liệu bảo vệ theo lần 09), `baocaoML-v1.docx` + `.pdf` (báo cáo hiện hành từ 24/12/2026; `nhom08ML.*` là bản trước đó, giữ để đối chiếu), `crop.ipynb`, `app.py`, `demo_core.py`, `data/README.md`, `outputs/crop_a_09`, `outputs/crop_b_09`.
- **Đã cũ, không lấy số liệu:** `data/crop_data2.csv` (lần chạy 02, bộ B cũ). Các tệp khác của giai đoạn trước (`nhom08m.*`, `nhom08/`, ghi chú và script 30/11–01/12) đã dọn ngày 24/12/2026, bản có trong git thì xem ở commit `9580419`.
- `crop_ml_crop_a_10.zip`, `crop_ml_crop_b_10.zip`: thử bộ B 22 cây, người dùng không chọn; không lấy số cho báo cáo.
- "Bộ B" = Karnataka, 18 cây chung với A. `crop_data2.csv` gọi là "bộ B cũ" và không nhắc trong báo cáo.

## Quy tắc làm việc
- Không commit, không push, không nhắc commit; người dùng tự làm.
- Không tự chạy lại notebook hay huấn luyện lại khi người dùng chưa yêu cầu. Không ghi đè `outputs/` cũ.
- Môi trường Python: `.venv` ở gốc repo (tạo 24/12/2026 từ `requirements.txt`). Không xóa `backups/rollback_thuc_nghiem_03_20261220_185551`: thư mục này chứa `.venv` cũ, giữ làm dự phòng.
- Chỉ sửa báo cáo khi được yêu cầu; sao lưu trước khi sửa. Không để hai AI cùng sửa một tệp.
- Không bịa số liệu, nguồn, chữ ký, minh chứng đóng góp. Test A và B đã từng xem, không gọi là test độc lập mới.
- Việc nhỏ thì tự quyết rồi báo lại; chỉ hỏi khi đổi hướng, sửa hàng loạt hoặc khó hoàn tác.

## Quy ước viết báo cáo
- Gọi là "đề tài", không gọi "đồ án" (dễ nhầm với đồ án tốt nghiệp; người dùng chốt 27/12/2026).
- Thuật ngữ: "tập train", "tập test", "tập kiểm định", "phần train/phần kiểm định của fold", "fold", "kiểm định chéo" ("CV" chỉ ở tiêu đề cột), "pH" (`ph` chỉ khi là tên cột), "k = 5" có khoảng trắng. Dùng "tối ưu", không dùng "cải tiến".
- Số: phần trăm 2 chữ số, dấu phẩy thập phân, bảng ghi "(%)" ở tiêu đề; precision/recall theo lớp 1 chữ số; chênh lệch ghi "điểm phần trăm"; làm tròn từ giá trị gốc. Ô trống ghi "-".
- Hình, bảng: tên in nghiêng; không có dòng "Nguồn: [n]" bên dưới. Sơ đồ vẽ bằng draw.io (giữ tệp `.drawio`), biểu đồ vẽ bằng matplotlib từ CSV; không dùng ảnh AI.
- Tài liệu tham khảo: chỉ nguồn có thật, đánh số theo thứ tự trích, không ghi ngày truy cập.
- Thân bài không ghi ngày quy trình, số lần chạy hay tên tệp nội bộ (để ở Phụ lục). Mở đầu đúng 1 trang, văn xuôi, không nêu kết quả. Phần chính 60–80 trang, không kể phụ lục.
- Lời cảm ơn chỉ dành cho giảng viên hướng dẫn, ngày để trống.
- Văn phong khẳng định; tránh rào đón ("có thể", "nhìn chung"), phủ định thừa ("không phải A mà là B") và câu khuôn mẫu.
- Viết "thu hẹp chênh lệch train–kiểm định", không viết k = 15 "giảm quá khớp" (lý do ở tệp bàn giao).
