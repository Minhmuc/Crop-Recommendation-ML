"""Sửa sau QA (Opus: lý thuyết/số liệu; Sonnet: trình bày). Văn bản theo số đã đánh lại."""
R = [
 ('; ba lớp này không xuất hiện ở Bảng 3.12.', '; cotton và kidneybeans không có dòng trong phần A của Bảng 3.12, còn blackgram có 0 lỗi KNN ở bảng đó.'),
 ('Mẫu rice có lượng mưa gần cận trên của jute do đó rơi vào vùng của jute trên cả năm đặc trưng này: bốn mẫu rice bị KNN dự đoán thành jute ở mục 3.3.3 đều có lượng mưa 186,8–200,9 mm.',
  'Bốn mẫu rice bị KNN dự đoán thành jute ở mục 3.3.3 có N, P, K và độ ẩm nằm trong khoảng của jute, còn lượng mưa 186,8–200,9 mm nằm trong hoặc sát cận trên của jute.'),
 ('và bỏ phiếu của 200 cây làm mờ', 'và việc lấy trung bình xác suất của 200 cây làm mờ'),
 ('chênh nhau không quá 1,4 điểm phần trăm', 'chênh nhau khoảng 1,4 điểm phần trăm'),
 ('Decision Tree yếu nhất trên B (F1 macro trên tập test 0,94745, độ lệch chuẩn kiểm định chéo 0,01165) vì cách một cây đơn đặt ranh giới cho lớp ít mẫu.',
  'Decision Tree yếu nhất trên tập test B (F1 macro 0,94745); lỗi đến từ cách một cây đơn đặt ranh giới cho lớp ít mẫu.'),
 ('dựa vào một ngưỡng học từ khoảng 20 mẫu.', 'dựa vào một ngưỡng học từ 38 mẫu tại nút, khoảng 20 mẫu mỗi lớp.'),
 ('nên không phải cây nào cũng chia hai lớp bằng cùng ngưỡng độ ẩm, và bỏ phiếu của 200 cây bù',
  'nên các cây chia hai lớp bằng những ngưỡng khác nhau, và trung bình xác suất của 200 cây bù'),
 ('sau khi chốt cấu hình đóng vai trò tương tự vòng ngoài.', 'sau khi chốt cấu hình, nên đóng vai trò tương tự vòng ngoài.'),
 ('xuất hiện đồng thời ở phần học và phần đánh giá;', 'xuất hiện đồng thời ở phần train và phần kiểm định của fold;'),
 ('Hai hạn chế đầu ảnh hưởng nhiều nhất: các kết luận của chương có giá trị với dữ liệu cùng phân bố với A, chưa phải với dữ liệu đồng ruộng.',
  'Hai hạn chế ảnh hưởng nhiều nhất là B trùng 88% đầu vào với A và tập test đã được xem trong quá trình phát triển; các kết luận của chương có giá trị với dữ liệu cùng phân bố với A và chưa được kiểm chứng trên dữ liệu đồng ruộng.'),
 (', quan trọng nhất là B phần lớn trùng đầu vào với A, tập test của hai bộ đã từng được sử dụng trong quá trình phát triển và các lớp tách nhau rất rõ.',
  ', quan trọng nhất là B trùng 88% đầu vào với A và tập test đã được xem trong quá trình phát triển.'),
 ('Prity và cộng sự chia 80/20 và so sánh chín mô hình, trong đó Random Forest đạt cao nhất [4]. Mancer và cộng sự cũng chia 80/20 và báo cáo Accuracy của từng mô hình trước và sau tinh chỉnh bằng tìm kiếm lưới [5].',
  'Cách chia dữ liệu và cách chọn cấu hình của hai nghiên cứu đã được trình bày ở mục 1.1.3 [4], [5].'),
 ('Cách đặt bài toán này giống nghiên cứu của Prity và cộng sự, trong đó chín mô hình học máy, gồm cả KNN, Decision Tree và Random Forest, được so sánh trên bộ dữ liệu 2.200 mẫu, 22 loại cây với cách chia 80/20 [4].',
  'Cách đặt bài toán này giống các nghiên cứu đã nêu ở mục 1.1.3 [4], [5].'),
 ('Random Forest cũng là mô hình có độ chính xác cao nhất trong nghiên cứu của Prity và cộng sự trên bộ dữ liệu này [4] (Bảng 3.10).', ''),
 ('Để đọc đúng các điểm 97–100%, cần so với mức đạt được khi không dùng thông tin từ đặc trưng.',
  'Mục 3.4.6 đã nêu các điểm test 97–100% phản ánh độ tách lớp cao của dữ liệu; mức sàn khi không dùng thông tin từ đặc trưng cho thêm một mốc so sánh.'),
 ('(Bảng 3.9) do lỗi tập trung', '(Bảng 3.9) là do lỗi tập trung'),
 ('Theo Hình 3.7, Decision Tree B nhầm bốn jackfruit thành arecanut và một cotton thành maize. Lớp jackfruit chỉ có năm mẫu test; recall của lớp này còn 0,20 và F1 còn 0,33333. Chênh lệch',
  'Theo Hình 3.7, ngoài bốn mẫu jackfruit, Decision Tree B còn nhầm một cotton thành maize. Lớp jackfruit chỉ có năm mẫu test nên recall của lớp này còn 0,200 và F1 còn 0,33333; chênh lệch'),
 ('Đường cong học tập xem kết quả thay đổi', 'Đường cong học tập (learning curve) xem kết quả thay đổi'),
 ('Vì số lỗi nhỏ, các chênh lệch này chỉ mang tính mô tả.', 'Số lỗi nhỏ nên Bảng 3.12 dùng để mô tả lỗi, chưa dùng để xếp hạng mô hình.'),
 ('điểm test bằng 1 vì vậy chỉ phản ánh', 'điểm test bằng 1 chỉ phản ánh'),
 ('Vì vậy, hiệu quả trên đồng ruộng', 'Hiệu quả trên đồng ruộng'),
 ('Trên B (Hình 3.9), hai đường', 'Trên B (khung phải của Hình 3.9), hai đường'),
 ('điểm 0,85795 vì vậy phản ánh', 'điểm 0,85795 phản ánh'),
]
RALL = [('KNN sau tối ưu', 'KNN tối ưu'), ('Learning curve', 'Đường cong học tập'), ('learning curve', 'đường cong học tập')]
R.append(('Chương đặt đề tài trong các nghiên cứu về khuyến nghị cây trồng, trình bày nguyên lý của Naive Bayes, cây quyết định, rừng ngẫu nhiên, cùng các chỉ số, cách chia dữ liệu và kiểm định McNemar dùng để đánh giá mô hình phân loại.',
          'Chương cũng trình bày các nghiên cứu liên quan, ba mô hình đối chiếu và cách đánh giá mô hình.'))
R.append(('Đây là cơ sở để Chương 2 phát biểu bài toán khuyến nghị cây trồng, mô tả dữ liệu, thuật toán KNN, cấu hình các mô hình so sánh, quy trình huấn luyện và thiết kế chương trình minh họa.',
          ''))
R.append((' Mọi mô hình vượt xa mức sàn đoán theo một lớp (F1 macro dưới 0,01).', ''))
R.append(('Chương 3 đã trình bày thực nghiệm trên bộ A và bộ B: khảo sát dữ liệu, kết quả của bốn mô hình, phân tích lỗi, tối ưu KNN và chương trình minh họa. Tối ưu cấu hình là thay đổi đóng góp nhiều nhất;',
          'Trong thực nghiệm trên bộ A và bộ B, tối ưu cấu hình là thay đổi đóng góp nhiều nhất cho KNN;'))
R.append(('Các kết quả cần được đọc trong những hạn chế ở mục 3.6.2, quan trọng nhất là', 'Hai hạn chế chính (mục 3.6.2) là'))
DEL = ['Hai hạn chế ảnh hưởng nhiều nhất là B trùng 88%', 'KNN B chỉ sai một mẫu maize thành cotton, tương ứng tỷ lệ sai 1/24']
