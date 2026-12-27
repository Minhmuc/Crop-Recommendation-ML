# Bàn giao giữa các AI (Claude Code ⇄ Codex)

Mỗi việc một tệp, mỗi tệp một dòng ở bảng dưới. Quy tắc và quy ước chung: [AGENTS.md](../../AGENTS.md).

1. **Đầu phiên:** đọc tệp này và tệp của việc mình làm. "AI giữ" là bên đang được sửa tệp của việc đó.
2. **Khi dừng hoặc xong:** ghi đè "Việc tiếp theo", ghi thêm một dòng vào "Lịch sử", cập nhật bảng dưới. Điều đã chạy ghi ở "Đã kiểm", điều chưa chạy ghi ở "Chưa kiểm".
3. **Giao việc cho AI kia:** ghi yêu cầu, tệp được sửa và tiêu chí xong vào "Việc tiếp theo", rồi đổi "AI giữ".
4. **Đóng việc:** chuyển tệp vào `da-xong/`, giữ dòng trong bảng.

| Tệp | Việc | Trạng thái | AI giữ | Việc tiếp theo |
|---|---|---|---|---|
| [bc-nhom08ML.md](bc-nhom08ML.md) | Báo cáo `baocaoML-v1` (thay `nhom08ML`) và chuẩn bị thi 28/12/2026 | Người dùng đã đọc hết, **chốt in** PDF 83 trang (24/12) | Chưa ai | In màu, một mặt; ôn bằng một tệp `docs/on-tap/on-tap.pdf`; cần sâu hơn thì xem `README.md` gốc (mục 4–7, 14–17; ví dụ tính tay ở mục 6.3 và 7). Không rà thêm. |
| [demo-web.md](demo-web.md) | Đưa demo Streamlit lên web | Đã lên web; `app.py` có bản mới ngày 28/12 (mục Mỗi mô hình dựa vào đâu), chạy thử trên máy đạt, chưa đăng | Chưa ai | Người dùng đăng `app.py`, reboot app, mở địa chỉ web, bật đủ bốn mô hình, thử kịch bản ở `README.md` gốc mục 12.3; lỗi `load_model` thì reboot app. |
| [vp-chuong2-3.md](da-xong/vp-chuong2-3.md) | Biên tập Chương 2–3 theo [bảng đề xuất](../ra_soat_20261223/de_xuat_van_phong_c2_c3.md) | Đóng, đã áp dụng 1A–4A và 5B, giữ tên Chương 3 | - | - |
| [bo-b-22-cay.md](da-xong/bo-b-22-cay.md) | Thử bộ B 22 cây, lần chạy 10 | Đóng: giữ 18 cây | - | - |
