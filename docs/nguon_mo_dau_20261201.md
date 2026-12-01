# Bằng chứng: cấu trúc phần Mở đầu của các nguồn tham chiếu (01/12/2026)

Trích bằng PyMuPDF; "p" là số trang PDF (không phải số in trên trang).

## A. Báo cáo trong máy

| Nguồn | Vị trí | Đề mục con | Độ dài | Ghi chú |
|---|---|---|---|---|
| `D:/Crop-Recommendation-ML/baocaonhom02.pdf` (Học máy, "Dự báo điện năng tiêu thụ của hộ gia đình…", GVHD TS. Nguyễn Tuấn Anh, 68 tr.) | p12 (in số xi) | Không | 1 trang, 3 đoạn | Đ1: bối cảnh + lý do (có trích [1],[2]); Đ2: tên đề tài, dữ liệu UCI [3], 4 nội dung theo định hướng GV (gộp mục tiêu + phương pháp + chỉ số MAE/RMSE/MAPE); Đ3: bố cục 4 chương. Không có đối tượng–phạm vi, không kết quả. |
| `D:/Crop-Recommendation-ML/Baocao_Nhom01.pdf` (tiểu luận Thị giác máy tính, "Nhận dạng chữ viết tay tiếng Việt mức dòng", 76 tr.) | p15–p17 (in số 1–3) | Có, đánh số: 1. Lý do chọn đề tài; 2. Mục tiêu và nhiệm vụ; 3. Đối tượng và phạm vi nghiên cứu; 4. Phương pháp thực hiện; 5. Bố cục báo cáo | ≈2,2 trang | Mục tiêu có "tổng quát" + gạch đầu dòng "cụ thể" + mục tiêu định lượng; phạm vi nêu rõ dữ liệu, cái KHÔNG xét, tài nguyên; phương pháp = lý thuyết + thực nghiệm (công cụ, seed 42, chia dữ liệu); bố cục mỗi chương một gạch đầu dòng. Không có mục kết quả. |
| `D:/Casting-Defect-Detection-CNN/bao_cao/baocaocodong_v4.pdf` (Học sâu, cùng nhóm, đã duyệt in) | p11 (in số x) | Không | 1 trang, 5 đoạn | Đ1 bối cảnh/lý do; Đ2 phương pháp CNN + tên đề tài; Đ3 mục tiêu + nội dung; Đ4 phạm vi (có câu "Khả năng ứng dụng được xem xét trong phạm vi dữ liệu…"); Đ5 bố cục. |
| Báo cáo nhóm 08 `D:/Crop-Recommendation-ML/nhom08m.pdf` | p10 (in số viii) | Không | 1 trang, 4 đoạn | Xem đánh giá trong báo cáo. |

## B. Mẫu/hướng dẫn của trường và trường khác

| Nguồn | Nội dung về Mở đầu |
|---|---|
| Mẫu ICTU `D:/Crop-Recommendation-ML/nhom08/Template_DA_KLTN_ICTU/chuong/phan_mo_dau.tex` | Tiêu đề "PHẦN MỞ ĐẦU", 5 đề mục `\section*` (không đánh số): Lý do chọn đề tài; Mục tiêu nghiên cứu ("mục tiêu tổng quát và các mục tiêu cụ thể"); Đối tượng và phạm vi nghiên cứu ("dữ liệu sử dụng và các giới hạn"); Phương pháp nghiên cứu; Cấu trúc báo cáo. |
| `D:/Crop-Recommendation-ML/nhom08/Huong_dan_su_dung_mau_DA_KLTN_ICTU.pdf` (9 tr.) | Chỉ hướng dẫn LaTeX; p2 nói thư mục `chuong/` chứa "phần mở đầu", không quy định nội dung. |
| Khoa CNTT, ĐH Kinh tế Quốc dân: https://fit.neu.edu.vn/post/mot-so-quy-dinh-viet-bao-cao-khoa-luan (đã mở) | Mở đầu 1–2 trang: dẫn nhập, tên đề tài, mục đích, phương pháp và **kết quả chính**. |
| UEF, Hướng dẫn viết KLTN: https://www.uef.edu.vn/newsimg/ktckt/UEF_TC-KT_HuongdanvietKLTN_2015.09.12.pdf (đã mở, p2 mục 1.3) | Mở đầu: Lý do chọn đề tài; Mục tiêu và câu hỏi nghiên cứu; Phương pháp (nguồn dữ liệu, cách xử lý); Phạm vi; Kết cấu. p3: số chương phải tương thích với mục tiêu. (Ngành kinh tế, dùng tham khảo thông lệ.) |
| Mẫu đồ án ĐH Nha Trang (Overleaf): https://www.overleaf.com/latex/templates/thesis-template-for-nha-trang-university/xmvfdjxwzxtp.pdf (đã mở, p9–p10) | Mở đầu đặt thành Chương 1 "Giới thiệu": 1.1 Đặt vấn đề (ví dụ "Ứng dụng Học máy xây dựng hệ thống nhận dạng hình ảnh"); 1.2 Mục tiêu của đề tài (gạch đầu dòng); 1.3 Cấu trúc của Đồ án. |
| Đã thử nhưng không đọc được | Quy định KLTN ĐH CNTT–ĐHQG HCM (daa.uit.edu.vn, PDF 13 tr. dạng ảnh, không có lớp chữ); luận văn PTIT (lỗi chứng chỉ); thư viện HPU (502); tệp HCMUS ctda (404). Không dùng làm bằng chứng. |

## C. Thông lệ rút ra
Các mục xuất hiện ở hầu hết nguồn: lý do chọn đề tài → mục tiêu → (đối tượng và) phạm vi → phương pháp → bố cục. "Kết quả chính" chỉ NEU yêu cầu. Độ dài 1–2 trang (NEU; N01 ≈2,2; N02 và DL 1 trang).
