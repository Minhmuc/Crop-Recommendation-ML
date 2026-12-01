# Khảo sát cách ghi TP/FP/FN/TN và cột nghĩa danh mục viết tắt (01/12/2026)

| Nguồn | Loại | Cách ghi TP/FP/FN | Cột nghĩa danh mục viết tắt | Trích | URL |
|---|---|---|---|---|---|
| Luận án Nguyễn Thị Trang, HV KH&CN (VAST), phân loại ảnh tổn thương da (đọc PDF trực tiếp) | cùng cấu trúc | Giữ ký hiệu Anh; dịch thành "dương tính đúng/giả", "âm tính đúng/giả"; kèm mô tả | Hai cột: Tiếng Anh, Tiếng Việt (TP = True positive = Dương tính đúng) | "TP là số mẫu dương tính đúng; … FN là số mẫu dương tính bị dự đoán sai" | https://gust.edu.vn/media/31/uftai-ve-tai-day31879.pdf |
| machinelearningcoban.com, Bài 33 (Vũ Hữu Tiệp) | giảng dạy | Giữ Anh, giải thích bằng mô tả | không có | "số lượng điểm của lớp positive được phân loại đúng là positive" | https://machinelearningcoban.com/2017/08/31/evaluation/ |
| Viblo, Ma trận nhầm lẫn | giảng dạy | Giữ Anh + mô tả (ví dụ mèo) | không có | "dự đoán là mèo nhưng thật ra không phải" | https://viblo.asia/p/ma-tran-nham-lan-cong-cu-khong-the-thieu-trong-machine-learning-2oKLnoE1VQO |
| Phạm Đình Khanh, Đánh giá mô hình phân loại | giảng dạy | Giữ Anh + mô tả | không có | "TP (True Positive): Tổng số trường hợp dự báo khớp Positive." | https://phamdinhkhanh.github.io/2020/08/13/ModelMetric.html |
| Slide HUST (SoICT) L9 Model assessment | giảng dạy | Tiếng Anh hoàn toàn (FNi, TPi...) | không có | "FNi (false negative): the number of instances inside ci…" | https://users.soict.hust.edu.vn/khoattq/ml-dm-course/L9-Model-assessment.pdf |
| Google ML Crash Course (vi) | giảng dạy | Theo bản tóm tắt của công cụ: TP "Dương tính thật", FP "Dương tính giả"; chưa tự kiểm bản gốc | không có | không trích được nguyên văn tiếng Việt | https://developers.google.com/machine-learning/crash-course/classification/thresholding?hl=vi |
| Google ML Glossary (vi) | giảng dạy | Phần chỉ số còn tiếng Anh, không dịch | không có | "An example in which the model correctly predicts the positive class." | https://developers.google.com/machine-learning/glossary/metrics?hl=vi |
| Unite.AI (vi), Ultralytics (vi) | giảng dạy (blog dịch) | Dịch + ký hiệu trong ngoặc: "Dương tính thật (TP)" (theo tóm tắt công cụ, chưa kiểm nguyên văn) | không có | không trích được | https://www.unite.ai/vi/what-is-a-confusion-matrix/ ; https://www.ultralytics.com/vi/glossary/confusion-matrix |
| Tập san SV NCKH HaUI số 12/2022, KNN/SVM bệnh cây trồng (đọc PDF) | cùng đề tài (gần) | Không có TP/FP/FN trong văn bản | không có | tìm "TP", "precision", "nhầm" không thấy | https://khcn.haui.edu.vn/media/KHCN/Tap san SV NCKH so 12/11.pdf |
| Luận văn VKU "Nghiên cứu và xây dựng hệ thống khuyến nghị cây trồng dựa trên mô hình học máy" | cùng đề tài | KHÔNG ĐỌC ĐƯỢC (ECONNREFUSED) | không đọc được | | https://elib.vku.udn.vn/handle/123456789/6258?mode=full |
| Luận văn PTITHCM Lê Đức Hòa Bình | cùng cấu trúc | KHÔNG ĐỌC ĐƯỢC (lỗi chứng chỉ) | không đọc được | | https://ptithcm.edu.vn/wp-content/uploads/2023/07/2020_HTTT_LeDucHoaBinh_LV.pdf |
| HCMUTE hướng dẫn trình bày ĐATN | quy định | Chỉ nêu quy tắc chung (theo tóm tắt tìm kiếm): có danh mục viết tắt xếp ABC ở đầu; viết tắt trong ngoặc lần đầu; chưa mở bản gốc | | | https://fgtfd.hcmute.edu.vn/Resources/Docs/SubDomain/fgtfd/ĐÀO TẠO/Biểu mẫu 20-3-2026/HUONG DAN TRINH BAY ĐATN.pdf |

## Kết luận
- Ký hiệu TP/FP/FN/TN: 100% nguồn đọc được giữ ký hiệu tiếng Anh. Kèm mô tả bằng lời: 4/4 nguồn giảng dạy tiếng Việt đã đọc trực tiếp (MLCB, Viblo, Khanh, luận án VAST). Dịch thuật ngữ ("dương tính thật/đúng, âm tính giả"): luận án VAST (đọc trực tiếp, dùng "dương tính đúng"), cộng 2-3 blog theo tóm tắt công cụ.
- Danh mục viết tắt: nguồn đọc trực tiếp duy nhất có danh mục (luận án VAST) dùng 2 cột Tiếng Anh | Tiếng Việt (tên đầy đủ + dịch), không dùng cột "ý nghĩa trong báo cáo". Chỉ 1 mẫu: chưa đủ để nói "phổ biến nhất".
- Không tìm được báo cáo tiếng Việt cùng đề tài khuyến nghị cây trồng có ma trận nhầm lẫn đọc được.
- Giới hạn: nhiều nội dung WebFetch qua mô hình tóm tắt; chỉ đánh dấu "đọc trực tiếp" cho PDF tôi tự trích bằng PyMuPDF.
