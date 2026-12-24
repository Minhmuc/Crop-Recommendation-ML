# Danh sách lỗi Chương 2 và 3 của `nhom08ML` (23/12/2026)

Rà bởi Claude Code và một phản biện độc lập. **ĐÃ SỬA ngày 23/12/2026** trong `nhom08ML.docx`; số mục, số trang, số bảng và hình dưới đây là của bản trước khi sửa (bản lưu: `backups/lan_10_sua_c23/nhom08ML.docx`). Khác đề xuất: V8 chỉ ghi N theo kg/ha vì notebook của tác giả không ghi P, K; T5 giữ đoạn trước Hình 3.13 để hai hình chung một trang; mục F giữ lề và giãn dòng cũ. Số trang là số in dưới trang. Dấu (*) là số tính lại từ dữ liệu và cách chia đã lưu ở `outputs/crop_{a,b}_09`, chưa có trong báo cáo.

**Kết luận:** không thấy số liệu sai. Còn 3 lỗi nặng về lập luận và lý thuyết, 9 lỗi vừa, 8 lỗi nhẹ, 7 lỗi trình bày. Mục lục khớp số trang; bảng, hình, công thức đánh số liên tục.

## A. Lỗi nặng, nên sửa trước khi in

| Mã | Vị trí | Lỗi và bằng chứng | Cách sửa |
|---|---|---|---|
| N1 | 2.3.3 (tr. 27–28), 3.4.1 (tr. 49), 3.4.6 (tr. 60) | 3.4.1 gọi mức chênh 9,05 điểm là "dấu hiệu quá khớp", nhưng Bảng 3.16 cho thấy mức này đến từ phiếu tự bầu: bỏ phiếu đó, điểm train B còn 74,14%, thấp hơn cả điểm kiểm định 74,44%. 3.4.6 lại so 4,05 điểm của KNN với 12,66 điểm của Random Forest như hai mức quá khớp cùng loại. | 3.4.1: "Mức chênh 9,05 điểm chủ yếu do mỗi mẫu train tự bầu cho chính nó (mục 3.4.2)". 2.3.3: báo trước rằng phiếu tự bầu chiếm 1/k, nên bước hai nghiêng về k lớn trong các cấu hình ngang điểm. 3.4.6: bỏ phép so với Random Forest. |
| N2 | 3.4.1 và Bảng 3.14 (tr. 49–50) | Mục nói về hạn chế của mô hình **ban đầu** nhưng dùng lỗi test của KNN **tối ưu** (ba mẫu rice, 303/330 lỗi). Ban đầu-7 chỉ nhầm rice thành jute 1 mẫu trên test A (*). Lấy lỗi test làm lý do tối ưu còn khiến người đọc nghĩ nhóm chỉnh mô hình theo test. | Bỏ đoạn "Trong ba mẫu rice…". Thay 303/330 bằng lỗi kiểm định chéo của Ban đầu-7 trên B: 1.467/1.687 lỗi (86,96%) thuộc 22 cặp lớp chồng lấn (*). Dòng "thang đo": ghi rõ Ban đầu-7 đã dùng StandardScaler, việc khảo sát nhằm tìm cách biến đổi tốt hơn. |
| N3 | 2.3.2 (tr. 26) | KNN là thuật toán chính nhưng chỉ có công thức khoảng cách. Trọng số, điểm lớp và nhãn dự đoán chỉ tả bằng lời; chưa nói xử lý đồng phiếu, dù test B có 67/1.988 mẫu đồng phiếu cao nhất (*). | Thêm hai công thức (2.5), (2.6): wᵢ = 1 hoặc 1/d(x, xᵢ); điểm lớp c = Σ wᵢ·𝕀(yᵢ = c) / Σ wᵢ, nhãn dự đoán là lớp có điểm lớn nhất. Thêm một câu: khi đồng phiếu, scikit-learn lấy nhãn đứng trước theo thứ tự bảng chữ cái; khi có láng giềng ở khoảng cách 0, chỉ các láng giềng đó được tính. |

## B. Lỗi vừa

| Mã | Vị trí | Lỗi và bằng chứng | Cách sửa |
|---|---|---|---|
| V1 | 2.5.1 (tr. 29) | Câu "KNN dùng đủ bảy đặc trưng" trái với 3.4.3–3.4.4, nơi thử cả 5 đặc trưng. Chương 2 chưa giới thiệu bốn phép thử của Chương 3: chọn đặc trưng bằng mutual information, so sánh bốn biến thể, đường cong học tập, đo thời gian. | Sửa thành "Lưới KNN dùng đủ bảy đặc trưng". Thêm mục 2.5.3 "Các thí nghiệm bổ sung" khoảng 120–150 chữ, nêu cả lý do giữ 5 đặc trưng. |
| V2 | 3.3 và 3.4 | Kết quả test của k = 15 xuất hiện trước phần giải thích vì sao chọn k = 15. "KNN tối ưu" có hai định nghĩa: quy tắc hai bước (2.3.3) và cao nhất trong bốn biến thể (3.4.1). | Đầu 3.3 thêm: "Kết quả KNN ở mục này thuộc cấu hình đã chốt bằng kiểm định chéo; quá trình chọn được trình bày ở mục 3.4". 3.4.1: chỉ giữ một định nghĩa. |
| V3 | 3.4.5 (tr. 58) và 2.3.3 | Bài viết kết quả đo "phù hợp với phân tích", nhưng 2.3.3 nói Ball-Tree dựng cây tốn hơn KD-Tree, còn Bảng 3.21 đo được Ball-Tree dựng nhanh hơn (3,37 so với 3,65 ms; 11,68 so với 12,33 ms). KD-Tree chỉ nhanh hơn vét cạn 1,5–1,7 lần vì vẫn phải xét khoảng 30–34% số mẫu train (*). | "KD-Tree truy vấn nhanh nhất, nhưng mức lợi thấp hơn ước lượng O(d·log n) vì mỗi truy vấn còn phải xét khoảng một phần ba số mẫu train. Thời gian dựng KD-Tree và Ball-Tree gần nhau ở cỡ dữ liệu này." |
| V4 | Bảng 3.23 (tr. 63) và 2.6 | Thiết kế có từ chối đầu vào sai và cảnh báo đồng phiếu, nhưng bảng kiểm tra không có hai ca này. Ô nhập đã chặn pH ngoài 0–14 và độ ẩm ngoài 0–100. | Chạy thử rồi thêm hai ca. Đầu vào sai: hàm kiểm tra đã từ chối pH 20, độ ẩm 120, NaN và thiếu trường (*). Đồng phiếu trên B: N 154,27; P 45,64; K 130,66; 26,31 °C; 74,88%; pH 6,36; mưa 117,77 mm, dự kiến coconut 5 và papaya 5; **chưa chạy trên giao diện**. |
| V5 | 3.3.3 (tr. 47) | "114, 88 và 36 lỗi" chỉ đếm nhầm lẫn trong nội bộ nhóm. Cộng theo lớp ở Bảng 3.11 lại ra 129, 90 và 44, nên người đọc tưởng sai số. | Viết "114 lỗi nhầm lẫn giữa ba lớp trong nhóm", tương tự cho hai nhóm kia và cho Random Forest. |
| V6 | Bảng 3.15 (tr. 51) | Cột "Trung bình A và B" không bằng trung bình hai cột bên cạnh (MinMaxScaler: 98,20 và 78,53 nhưng ghi 88,03), vì mỗi cột lấy điểm cao nhất của một cấu hình khác nhau. | Thêm chú thích dưới bảng: "Mỗi cột lấy giá trị cao nhất riêng, nên cột cuối có thể khác trung bình cộng của hai cột A và B." |
| V7 | 3.4.2 (tr. 51), 3.4.6 (tr. 60) | Cấu hình bị loại (k = 11, trọng số theo khoảng cách) hơn 0,45 điểm và còn ổn định hơn: SD 0,35 (A) và 0,98 (B), so với 0,95 và 2,14. Bài chỉ nêu phần điểm. Phần thời gian chỉ so lúc fit, trong khi KNN tốn lúc dự đoán: trên B, KNN khoảng 80 ms mỗi fold, Random Forest khoảng 72 ms. | Bổ sung SD vào câu đánh đổi; thêm thời gian dự đoán ở 3.4.6. |
| V8 | 2.2.2, Bảng 2.3 (tr. 22); 3.1.2 (tr. 32) | Có nói A thiếu đơn vị N, P, K nhưng bỏ trống đơn vị của B; `data/README.md` ghi notebook của tác giả B dùng kg/ha. 3.1.2 không nêu cấu hình máy, dù Bảng 3.21 ghi thời gian "phụ thuộc máy chạy". | Thêm: "Ở B, notebook của tác giả ghi N, P, K theo kg/ha". Thêm cấu hình máy: AMD Ryzen 7 5800H, RAM 16 GB, Windows 11 (máy hiện tại, nhóm xác nhận). |
| V9 | Bố cục | 3.3.1 hơn 1.000 chữ, gộp kết quả với phân tích lưới. 3.4.6 gần 900 chữ, nhắc lại số của 3.3 và chứa cả kiểm định McNemar. 2.3.3 ghép cách tìm láng giềng với quy tắc chọn. 3.4.6 và 3.3.3 cùng mang cụm "khả năng tổng quát hóa". | Xem mục E. |

## C. Lỗi nhẹ

| Mã | Vị trí | Cách sửa |
|---|---|---|
| H1 | Bảng 3.16 và 3.4.2 | "bỏ phiếu tự bầu" đọc thành "đi bỏ phiếu". Đổi thành "đã loại phiếu tự bầu". |
| H2 | 2.1 (tr. 20) | PDF in n_a và n_β trong khi tập là {A, B}. Sửa thành n_A, n_B. |
| H3 | 2.1 (tr. 20) | "mức tham chiếu mà KNN cần đạt hoặc vượt": trên A, KNN thấp hơn mức này. Đổi thành "mức tham chiếu để đánh giá KNN". |
| H4 | 3.2.3 (tr. 37) và 3.3.3 (tr. 45) | Lượng mưa của ba mẫu rice nêu hai lần, lần đầu trước khi có mô hình. Xóa ở 3.2.3. |
| H5 | 3.2.3 (tr. 35) | Tương quan của B (0,788; 0,565; 0,505) lấy từ "bảng đã lưu", người đọc không thấy. Vẽ Hình 3.4 thành hai khung A và B từ `tuong_quan_train.csv`. |
| H6 | 3.2.4 (tr. 38) | Tên mục có "so sánh trước–sau" nhưng không có so sánh. Đổi thành "Chất lượng dữ liệu và mức chồng lấn giữa các lớp". Định nghĩa "giao nhau ở cả bảy đặc trưng": khoảng nhỏ nhất–lớn nhất của hai lớp giao nhau ở mọi đặc trưng. |
| H7 | Bảng 3.5, 3.16, 3.18, 3.20 | Tiêu đề "F1 macro tập train" nhưng số liệu tính trên phần train của fold. Đổi thành "F1 macro phần train". |
| H8 | 2.6, 3.5.2, 3.5.3 | Quy tắc kiểm tra đầu vào, Streamlit và ví dụ 8/15–7/15 được kể lại nhiều lần. Rút gọn 3.5.3. |

## D. Trình bày

| Mã | Vị trí | Lỗi | Cách sửa |
|---|---|---|---|
| T1 | 22 đoạn, ví dụ "Theo giáo trình…" (tr. 25), "Vét cạn…" (tr. 26), cả mục 2.6, "Độ sâu tối đa…" (tr. 41) | Thụt đầu dòng 0,8 cm và giãn dòng cố định 22 pt; 112 đoạn còn lại thụt 1,0 cm, giãn 1,5 dòng. Nhìn trang in thấy lệch. | Bỏ định dạng riêng, để theo kiểu `NoiDung`. |
| T2 | Trang 24 (12 cm), 47 (11 cm), 42 (9 cm), 33 (6 cm), 37 (6 cm) | Cuối trang trống nhiều vì hình, bảng bị đẩy sang trang sau. Trang 31 là cuối chương nên chấp nhận được. | Đưa đoạn văn kế tiếp lên trước hình hoặc bảng. Làm sau cùng, vì sửa nội dung sẽ đổi trang. |
| T3 | Hình 2.3 (tr. 31) | Chữ nhỏ; nhãn "7 chỉ số", "kết quả" bị mũi tên cắt ngang. | Tăng cỡ chữ, dời nhãn lên trên mũi tên trong tệp `.drawio`. |
| T4 | Hình 3.13, 3.14 (tr. 62–63) | Chữ trong ảnh chụp rất nhỏ, khó đọc khi in. | Chụp lại, cắt sát vùng cần xem. |
| T5 | Trang 62 | Đoạn nói về Hình 3.14 nằm trước Hình 3.13. | Chuyển đoạn này xuống sau Hình 3.13. |
| T6 | Bảng 3.10 (tr. 45) | Ghi "%" trong từng ô, các bảng khác ghi "(%)" ở tiêu đề. | Chuyển về tiêu đề cột. |
| T7 | Bảng 3.13–3.15, 3.18, 3.20, 3.21 | Chữ căn sát mép trên ô; các bảng khác căn giữa theo chiều dọc. | Căn giữa thống nhất. |

## E. Đề xuất bố cục (cần người dùng duyệt)

| Hiện tại | Đề xuất |
|---|---|
| 2.3.3. Cấu trúc tìm kiếm và không gian khảo sát | 2.3.3. Cách tìm láng giềng; 2.3.4. Không gian khảo sát và quy tắc chọn cấu hình |
| 2.5.2 là mục cuối của 2.5 | Thêm 2.5.3. Các thí nghiệm bổ sung |
| 3.3.1 gồm cả phân tích lưới | 3.3.1. Kết quả kiểm định chéo; 3.3.2. Ảnh hưởng của siêu tham số ở ba mô hình đối chiếu (kèm Bảng 3.7) |
| 3.3.2. Đánh giá trên tập test và so sánh mô hình | 3.3.3, nhận thêm Hình 3.12, McNemar (từ 3.4.6) và mức sàn (từ 3.6.1) |
| 3.3.3. Phân tích lỗi và khả năng tổng quát hóa | 3.3.4, nhận thêm phân tích K của coconut và papaya (từ 3.6.1) |
| 3.4.6. Lựa chọn mô hình cuối và khả năng tổng quát hóa | 3.4.6. Lựa chọn mô hình cuối, bỏ phần lặp số |
| 3.6.1. Thảo luận | Giữ, viết lại thành ý tổng hợp sau khi chuyển hai phần trên |

Các mục khác giữ nguyên. Đổi số mục kéo theo cập nhật mọi chỗ ghi "mục 3.3.3", "mục 3.4.6" trong toàn bài và mục lục.

## F. Độ dài và quy cách
- Phần chính 66 trang, nằm trong mức 60–80 trang không kể phụ lục của `docs/Huong-dan-viet-do-an_-khoa-luan-tot-nghiep.doc`. Chương 2 dài 12 trang, Chương 3 dài 34 trang. Phần thêm ở A và B được bù một phần bởi phần lặp bị cắt.
- **Khác hướng dẫn:** hướng dẫn quy định lề trái 3,5 cm, lề trên và dưới 2,5 cm, giãn dòng 1,3. Báo cáo dùng lề trái 3 cm, trên và dưới 2 cm, giãn 1,5, giống `dangbaocao.docx` và bản `nhom08m` trước đây. Người dùng quyết định theo bên nào.

## G. Đã kiểm và chưa kiểm
- Phản biện đối chiếu Bảng 3.5–3.7, 3.12, 3.15, 3.16, 3.18, 3.21 với CSV và tính lại thống kê, tương quan, cặp lớp chồng lấn, McNemar, ngưỡng chọn k: khớp. Claude Code tính lại các số (*) mới dùng để sửa.
- **Chưa kiểm:** số của [4], [5] ở Bảng 3.10; ý trích từ giáo trình [1]; giấy phép trên GitHub và Kaggle; ca đồng phiếu trên giao diện; từng ô Bảng C.1, C.2.
