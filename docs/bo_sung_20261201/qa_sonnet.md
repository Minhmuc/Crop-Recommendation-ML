# QA văn phong và trình bày (Sonnet) - bản b4

## Phải sửa
1. Tr.47 (3.4.1): "Tên gọi các biến thể KNN dùng trong mục 3.4 được giải thích ở Bảng 3.11." Sai số bảng (3.11 là cặp nhãn sai). Sửa: "... ở Bảng 3.14."
2. Tr.46: "Chênh lệch giữa Accuracy và F1 macro của mô hình này (Bảng 3.9) do lỗi tập trung ở lớp jackfruit ít mẫu." Thiếu động từ. Sửa: "... là do lỗi tập trung ở lớp jackfruit ít mẫu."
3. Tr.46-47: ý "KNN sai một mẫu maize thành cotton" lặp ba lần (đầu tr.46, cuối tr.46, đầu tr.47); "Decision Tree nhầm bốn jackfruit thành arecanut" lặp hai lần (tr.46). Gộp: giữ đoạn đầu tr.46 cho precision/recall, xóa câu "KNN B chỉ sai một mẫu maize thành cotton, tương ứng tỷ lệ sai 1/24 ở lớp maize." và rút đoạn Hình 3.7 còn "Hình 3.7 cho thấy Decision Tree nhầm bốn mẫu jackfruit thành arecanut."
4. Tr.42: trống khoảng 40% trang (sau mục 3.3.3, Hình 3.6 đẩy sang tr.43). Đổi chỗ: đặt Bảng 3.11 (nhỏ) lên ngay sau đoạn dẫn, Hình 3.6 sau; hoặc thu Hình 3.6 để vừa tr.42. Ở tr.43, chú thích Hình 3.6 dính tiêu đề Bảng 3.11, cần cách một dòng.
5. Tr.61: Bảng 3.24 tiêu đề cột nền xanh lá, chữ nhỏ, căn trái, khác mọi bảng khác (viền đen, nền trắng, căn giữa). Đổi theo định dạng Bảng 3.10/3.12.
6. Hình 3.5 (tr.35), Hình 3.9 (tr.54): tên lớp trên trục, nhãn tick và chú giải quá nhỏ khi in A4. Vẽ lại với cỡ chữ ≥ 7 pt khi in (Hình 3.5 chia thành hai hình nếu cần; Hình 3.9 tăng cỡ chữ, bỏ bớt tick). Hình 2.1 chú thích dưới và Hình 2.3 (tr.29) cũng nhỏ; Hình 2.3 nên phóng to.
7. Tr.54 (3.4.5): thứ tự trình bày "Trên B (Hình 3.9) ..." rồi mới "Khung trái của Hình 3.9 là ... A", và hình nằm sau cả hai đoạn. Đảo: trình bày A trước, B sau, hoặc đưa Hình 3.9 lên sau câu "Learning curve ... (Bảng 3.20)".

## Nên sửa
8. Thuật ngữ: "Learning curve" (tr.47-48, 52-54, Bảng 3.15, Hình 3.9) lẫn "Đường cong học tập" (mục 1.4.2, tiêu đề 3.4.5). Ở 3.4.5 ghi "Đường cong học tập (learning curve)" một lần, sau đó dùng "đường cong học tập"; đổi cả danh mục hình/Bảng 3.15.
9. Thuật ngữ: Kết luận tr.63 "KNN sau tối ưu" và tr.38 "mô hình KNN sau tối ưu" -> "KNN tối ưu". Tr.17: "phần học và phần đánh giá" -> "phần train và phần kiểm định của fold".
10. Tr.44: "Vì số lỗi nhỏ, các chênh lệch này chỉ mang tính mô tả." -> "Số lỗi nhỏ nên Bảng 3.12 dùng để mô tả, chưa đủ cơ sở xếp hạng mô hình." (giữ ý hạn chế, bỏ "chỉ mang tính").
11. Tr.41: "điểm test bằng 1 vì vậy chỉ phản ánh tập test này." -> "điểm test bằng 1 chỉ áp dụng cho tập test này."
12. Lặp ý: Prity (RF cao nhất, 80/20, 9 mô hình) xuất hiện ở 1.1.3, 2.1 (tr.21), 3.3.2, 3.4.6. Ở 2.1 rút còn "Cách đặt bài toán theo [4] (mục 1.1.3)"; ở 3.4.6 bỏ câu "Random Forest cũng là mô hình ... Prity ... (Bảng 3.10)".
13. Đoạn quá dày số, khó đọc: tr.45 đoạn "Với KNN trên A, rice và jute ..." (17 dòng), tr.39 đoạn Decision Tree độ sâu 5, tr.55 đoạn so sánh KNN-Gaussian NB, tr.56 đoạn "Lựa chọn mô hình cuối" (14 dòng), tr.60 đoạn Decision Tree/jackfruit (22 dòng), tr.29 đoạn "Luồng xử lý gồm năm khối". Tách mỗi đoạn thành 2-3 đoạn theo ý (mô hình/lớp/kết luận); 3.6.1 tách phần "mức sàn" và phần Decision Tree.
14. Tr.44: "recall ... còn 0,20" (tr.46) lệch với "0,200" ở Bảng 3.13; thống nhất 0,200.
15. Tr.62: chương 3 chỉ còn 4 dòng trên trang riêng. Rút 4-5 dòng ở 3.6-3.7 (ví dụ bớt câu ở đoạn 3.6.1) để kết luận chương vừa tr.61.
16. Bảng 3.13 tách hai trang (tr.44-45) có lặp tiêu đề cột, chấp nhận; tuy nhiên đặt "Bảng 3.13" sát đầu tr.45 nếu chỉnh được.

## Đã kiểm, khớp
Mục lục, danh mục hình/bảng khớp tiêu đề và số trang (1.1.3 đến Bảng 3.24). Trích dẫn [1]-[19] theo thứ tự xuất hiện. Công thức (1.1)-(1.17), (2.1)-(2.4) liên tục. Không còn "cải tiến"; "CV" chỉ ở tiêu đề cột.
