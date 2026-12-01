# Bản nháp phần MỞ ĐẦU — Phương án B (có đề mục con theo mẫu ICTU)

> Mọi số liệu và trích dẫn lấy từ chính báo cáo `nhom08m.pdf`: mục 2.1 ([9]), 2.2.1–2.2.4 ([10], [11]), 2.3.1, 2.5, 2.6, 3.1, 3.5, Kết luận. Không thêm nguồn mới.
> Các chỗ đánh dấu **[XÁC NHẬN]** cần người dùng quyết định.
> Dự kiến khoảng 1,6–1,9 trang A4 (Times New Roman 13, giãn dòng 1,5) nếu bỏ mục 5; khoảng 2 trang nếu giữ mục 5.

---

**MỞ ĐẦU** **[XÁC NHẬN: mẫu ICTU ghi "PHẦN MỞ ĐẦU"; báo cáo hiện tại, N01, N02 và báo cáo DL đều ghi "MỞ ĐẦU"]**

**1. Lý do chọn đề tài**

Lựa chọn loại cây trồng phù hợp với điều kiện đất và khí hậu là một bước cần cân nhắc khi lập kế hoạch canh tác. Các chỉ số như hàm lượng nitơ, phospho, kali, pH của đất, nhiệt độ, độ ẩm và lượng mưa mô tả trực tiếp điều kiện đó. Khi đã có dữ liệu gồm các chỉ số này và loại cây tương ứng, việc gợi ý cây trồng được phát biểu thành bài toán phân loại có giám sát: từ bảy giá trị đầu vào, mô hình đưa ra loại cây phù hợp. Prity và cộng sự đã đặt bài toán theo cách này và so sánh chín mô hình học máy, gồm KNN, Decision Tree và Random Forest, trên bộ dữ liệu 2.200 mẫu, 22 loại cây [9].

Đề tài phù hợp để thực hành trọn vẹn quy trình học máy của học phần, từ khảo sát và làm sạch dữ liệu, chọn và đánh giá mô hình đến tối ưu và triển khai. Dữ liệu dạng bảng gồm bảy đặc trưng số và có kích thước vừa phải, thuận lợi để khảo sát ảnh hưởng của chuẩn hóa, độ đo khoảng cách và số láng giềng. KNN dự đoán dựa trên các mẫu gần nhất, nên mỗi khuyến nghị đều giải thích được bằng những bản ghi cụ thể trong tập train. Vì vậy, nhóm chọn đề tài "Khuyến nghị loại cây trồng phù hợp dựa trên đặc điểm thổ nhưỡng và khí hậu", với KNN là phương pháp chính.

**2. Mục tiêu nghiên cứu**

Mục tiêu tổng quát của đề tài là xây dựng, đánh giá và tối ưu mô hình KNN khuyến nghị cây trồng từ bảy đặc trưng đất và khí hậu, sau đó sử dụng mô hình trong một ứng dụng web minh họa. Các mục tiêu cụ thể gồm:

– Khảo sát, làm sạch và chuẩn bị hai bộ dữ liệu cây trồng, kiểm soát rò rỉ dữ liệu giữa tập train và tập test.
– Xây dựng KNN và so sánh với Gaussian Naive Bayes (mô hình cơ sở), Decision Tree và Random Forest trong cùng điều kiện đánh giá.
– Tối ưu KNN qua cấu hình siêu tham số, phương pháp chuẩn hóa và lựa chọn đặc trưng; đo đóng góp của từng thay đổi.
– Phân tích lỗi theo từng lớp và các cặp nhãn dễ nhầm.
– Lưu mô hình cuối và xây dựng ứng dụng web gợi ý tối đa ba loại cây kèm các láng giềng gần nhất.

**3. Đối tượng và phạm vi nghiên cứu**

Đối tượng nghiên cứu là thuật toán KNN cho bài toán phân loại đa lớp trên dữ liệu dạng bảng, cùng ba mô hình đối chiếu. Phạm vi nghiên cứu như sau:

– Dữ liệu: hai tệp crop_data1.csv (bộ A) và crop_data2.csv (bộ B) lấy từ kho GitHub KRUTHIKTR [10]; mô tả bộ A được đối chiếu với Crop Recommendation Dataset trên Kaggle [11]. Bộ A có 2.200 mẫu, 22 lớp, mỗi lớp 100 mẫu. Bộ B có 1.796 mẫu ban đầu, còn 1.693 mẫu thuộc 19 lớp sau loại trùng, số mẫu giữa các lớp chênh lệch. Hai bộ được thực nghiệm riêng và giữ hệ nhãn của từng bộ.
– Đầu vào gồm bảy đặc trưng N, P, K, nhiệt độ, độ ẩm, pH và lượng mưa; đầu ra là tên một loại cây. Dữ liệu không ghi địa điểm, thời điểm đo và đơn vị của N, P, K, vì vậy kết quả của đề tài được đánh giá trên các bản ghi của hai bộ dữ liệu này.
– Ứng dụng web là chương trình minh họa cách sử dụng mô hình. Điểm của mỗi gợi ý là tỷ lệ phiếu của các láng giềng, không phải xác suất canh tác thành công.

**4. Phương pháp nghiên cứu**

Nhóm kết hợp nghiên cứu lý thuyết với thực nghiệm. Về lý thuyết, nhóm tổng hợp kiến thức về quy trình học máy, phân tích khám phá, tiền xử lý dữ liệu, thuật toán KNN và các mô hình so sánh từ giáo trình học phần, tài liệu scikit-learn và các bài báo liên quan. Về thực nghiệm, nhóm thực hiện các bước sau:

– Chia dữ liệu thành tập train và tập test theo tỷ lệ khoảng 80/20 ở mức nhóm, phân tầng theo nhãn với seed 42; trong tập train, tạo năm fold kiểm định chéo dùng chung cho mọi mô hình.
– Đặt các bước chuẩn hóa trong chuỗi xử lý (Pipeline) để fit riêng ở từng fold; dùng tìm kiếm lưới khảo sát 162 cấu hình KNN và chọn cấu hình có F1 macro trung bình cao nhất trước khi đánh giá trên tập test.
– Đánh giá mô hình bằng Accuracy, F1 macro, ma trận nhầm lẫn và chỉ số từng lớp; dùng kiểm định McNemar để so sánh hai mô hình trên cùng tập test.
– Cài đặt thực nghiệm bằng Python và scikit-learn trong notebook Jupyter; xây dựng ứng dụng minh họa bằng Streamlit.

**5. Kết quả đạt được** **[XÁC NHẬN: mục tùy chọn. Mẫu ICTU không có; quy định Khoa CNTT – NEU yêu cầu nêu "kết quả chính". Nếu bỏ, đánh số lại mục 6 thành 5]**

Đề tài đã xây dựng quy trình học máy hoàn chỉnh cho hai bộ dữ liệu, từ làm sạch dữ liệu đến ứng dụng minh họa. Sau tối ưu, KNN đạt F1 macro 0,97714 trên tập test A và 0,99760 trên tập test B; tối ưu cấu hình là thay đổi đóng góp nhiều nhất. Mô hình cuối giữ đủ bảy đặc trưng và được dùng trong ứng dụng web vì mỗi khuyến nghị giải thích được qua các láng giềng gần nhất.

**6. Cấu trúc báo cáo** **[XÁC NHẬN: mẫu ICTU dùng "Cấu trúc báo cáo"; N01 dùng "Bố cục báo cáo"]**

Ngoài phần Mở đầu, Kết luận, Tài liệu tham khảo và Phụ lục, báo cáo gồm ba chương:

– Chương 1. Cơ sở lý thuyết: tổng quan về học máy, dữ liệu và phân tích khám phá, tiền xử lý và biểu diễn đặc trưng, quá trình học và khả năng tổng quát hóa, quy trình học máy và khả năng tái lập.
– Chương 2. Phương pháp và mô hình: phát biểu bài toán và mục tiêu, thu thập và tiền xử lý dữ liệu, thuật toán KNN, các mô hình so sánh và tổ chức quy trình huấn luyện.
– Chương 3. Thực nghiệm và đánh giá kết quả bài toán khuyến nghị cây trồng: điều kiện thực nghiệm, kết quả khảo sát và chuẩn bị dữ liệu, kết quả huấn luyện và đánh giá mô hình, tối ưu KNN, lưu mô hình và chương trình minh họa.

---

## Ghi chú cho người sửa

1. **Đã bỏ** câu "Phạm vi ứng dụng trong canh tác thực tế còn cần được kiểm chứng" (rào đón, đặt sai chỗ ở đoạn lý do). Ý giới hạn được nói dạng khẳng định ở mục 3 ("kết quả… được đánh giá trên các bản ghi của hai bộ dữ liệu này"); hướng kiểm chứng thực địa đã có trong Kết luận.
2. **Đã bỏ** câu "Các ví dụ và hình minh họa trong Chương 1 lấy từ tài liệu tham khảo…": thân Chương 1 đã ghi nguồn ngay khi dẫn hình (ví dụ Hình 1.3, 1.4 "của NIST", Hình 1.5 "ví dụ của scikit-learn", Hình 1.9 "từ giáo trình"). Nếu GVHD muốn giữ thì chuyển thành một câu mở đầu Chương 1.
3. **Đã bỏ** đoạn "Báo cáo trình bày thống kê dữ liệu, cấu hình và kết quả kiểm định chéo…" vì trùng với mục Cấu trúc báo cáo.
4. Không đưa link mã nguồn, không lời cam đoan (theo góp ý GVHD). Thuật ngữ: tập train/tập test, kiểm định chéo, pH, fold.
5. Câu mở đầu mục 1 ("một bước cần cân nhắc khi lập kế hoạch canh tác") là nhận định chung, không gắn số liệu nên không cần trích dẫn mới. **[XÁC NHẬN]** nếu GVHD muốn có nguồn cho bối cảnh nông nghiệp thì cần nguồn thật, nhóm chưa có trong TLTK.
6. Tên StratifiedGroupKFold, GridSearchCV có thể thêm trong ngoặc ở mục 4 nếu muốn khớp Chương 2; bản nháp để tiếng Việt cho gọn.

---

# Phương án A (văn xuôi, không đề mục) — dàn ý 5 đoạn, ≈1,3–1,5 trang

Dùng lại đúng các câu của bản B, gộp thành đoạn, giống báo cáo DL đã duyệt in:
- Đ1 Lý do chọn đề tài (= mục 1, hai đoạn gộp hoặc giữ hai).
- Đ2 Mục tiêu: một câu tổng quát + một câu liệt kê nội dung (dữ liệu → so sánh 4 mô hình → tối ưu → phân tích lỗi → ứng dụng).
- Đ3 Đối tượng, phạm vi (= mục 3 viết liền, bỏ gạch đầu dòng).
- Đ4 Phương pháp (= mục 4 viết liền).
- Đ5 Cấu trúc báo cáo (giữ ba câu như bản hiện tại, bỏ câu về hình Chương 1).
