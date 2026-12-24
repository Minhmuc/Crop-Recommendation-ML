"""Sửa 27 lỗi và bố cục Chương 2-3 của nhom08ML (23/12/2026). Đọc backups/lan_10_sua_c23/nhom08ML.docx, ghi ml_a.docx.
Văn bản mới dùng số bảng, số hình CŨ; cuối script đánh lại số theo thứ tự xuất hiện."""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).parent))
from tv import *
from docx.oxml import parse_xml
RA=G+'backups/lan_10_sua_c23/ml_a.docx'
sty=lambda e:(lambda s:s.get(qn('w:val')) if s is not None else '')(e.find(qn('w:pPr')+'/'+qn('w:pStyle')))
mucluc=lambda e:'PAGEREF' in ''.join(i.text or '' for i in e.iter(qn('w:instrText')))
B={re.match(r'Bảng [\dA-C]+\.\d+',tx(e)).group()[5:]:(e,e.getnext()) for e in P if sty(e)=='BangBieu'}
def doi(i,*cap):
    for a,b in cap: thay(P[i],a,b)
def dua(sau_e,*es):
    for e in es: sau_e.addnext(e); sau_e=e
    return sau_e
def them(e,chu): return sau(e,P[317],chu)
def muc(e,chu): return sau(e,P[378],chu)
# ---- tham chiếu mục (2.3.3 -> 2.3.4 ở chỗ nói quy tắc; 3.3.3 -> 3.3.4; 3.4.6 -> 3.3.3)
for e in P:
    if not mucluc(e) and not sty(e).startswith('Heading') and 'mục 3.3.3' in tx(e):
        while 'mục 3.3.3' in tx(e): thay(e,'mục 3.3.3','mục 3.3.4')
for i in (374,488): doi(i,('mục 2.3.3','mục 2.3.4'))
doi(448,('mục 3.4.6','mục 3.3.3'))
# ==== CHƯƠNG 2
doi(324,('là mức tham chiếu mà KNN cần đạt hoặc vượt','là mức tham chiếu để đánh giá KNN'))
# n_A, n_B viết bằng chỉ số dưới thật
e=P[318]; a,b=tx(e).split('nₐ = 2.200 và nᵦ = 9.940'); datchu(e,a+'n'); r0=[r for r in e.iter(qn('w:r'))][-1]
for chu,duoi in (('A',1),(' = 2.200 và n',0),('B',1),(' = 9.940'+b,0)):
    r=deepcopy(r0); t=r.find(qn('w:t')); t.text=chu; t.set(qn('xml:space'),'preserve')
    if duoi:
        pr=r.find(qn('w:rPr'))
        if pr is None: pr=OxmlElement('w:rPr'); r.insert(0,pr)
        v=OxmlElement('w:vertAlign'); v.set(qn('w:val'),'subscript'); pr.append(v)
    e.append(r)
doi(333,('Nguồn của A không nêu đơn vị của N, P, K và kỳ tích lũy của lượng mưa; pH không có đơn vị.','Nguồn của A không nêu đơn vị của N, P, K và kỳ tích lũy của lượng mưa; pH không có đơn vị. Ở B, notebook của tác giả ghi N theo kg/ha, còn đơn vị của P và K chưa được ghi rõ.'))
# N3: công thức trọng số và điểm lớp
M='xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
CP='<m:ctrlPr><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr></m:ctrlPr>'
mr=lambda s:f'<m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math" w:cs="Cambria Math"/></w:rPr><m:t xml:space="preserve">{s}</m:t></m:r>'
sb=lambda a,b:f'<m:sSub><m:sSubPr>{CP}</m:sSubPr><m:e>{mr(a)}</m:e><m:sub>{mr(b)}</m:sub></m:sSub>'
fr=lambda a,b:f'<m:f><m:fPr>{CP}</m:fPr><m:num>{a}</m:num><m:den>{b}</m:den></m:f>'
ny=lambda lo,x:f'<m:nary><m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="subSup"/><m:supHide m:val="1"/>{CP}</m:naryPr><m:sub>{lo}</m:sub><m:sup/><m:e>{x}</m:e></m:nary>'
def congthuc(sau_e,trong,so):
    c=sao(P[354]); o=[x for x in c if x.tag.endswith('}oMath')][0]; o.addprevious(parse_xml(f'<m:oMath {M}>{trong}</m:oMath>')); c.remove(o); thay(c,'(2.4)',so); sau_e.addnext(c); return c
Nk=mr('i ∈ ')+sb('N','k')+mr('(x)'); wi=sb('w','i')
datchu(P[355],'Gọi Nₖ(x) là tập k láng giềng gần nhất của mẫu x. Trọng số của láng giềng thứ i được tính theo công thức (2.5): với uniform, mỗi láng giềng có một phiếu; với distance, trọng số bằng nghịch đảo khoảng cách nên mẫu gần có ảnh hưởng lớn hơn [19].')
q=congthuc(P[355],wi+mr(' = 1  (uniform);    ')+wi+mr(' = ')+fr(mr('1'),sb('d','p')+mr('(x, ')+sb('x','i')+mr(')'))+mr('  (distance)'),'(2.5)')
datchu(P[356],'Điểm của lớp c là tổng trọng số các láng giềng mang nhãn c chia cho tổng trọng số trong lân cận, như công thức (2.6), trong đó 𝕀(·) bằng 1 khi điều kiện đúng và bằng 0 khi sai. Nhãn dự đoán là lớp có điểm cao nhất, như công thức (2.7) [19].')
body.remove(P[356]); q.addnext(P[356])
q=congthuc(P[356],sb('s','c')+mr('(x) = ')+fr(ny(Nk,wi+mr(' 𝕀(')+sb('y','i')+mr(' = c)')),ny(Nk,wi)),'(2.6)')
q=congthuc(q,mr('ŷ = ')+f'<m:func><m:funcPr>{CP}</m:funcPr><m:fName><m:limLow><m:limLowPr>{CP}</m:limLowPr><m:e>'+mr('argmax').replace('<w:rPr>','<m:rPr><m:sty m:val="p"/></m:rPr><w:rPr>')+f'</m:e><m:lim>{mr("c")}</m:lim></m:limLow></m:fName><m:e>'+sb('s','c')+mr('(x)')+'</m:e></m:func>','(2.7)')
q=them(q,'Với uniform, điểm của một lớp bằng tỷ lệ phiếu của lớp đó. Khi hai lớp có số phiếu cao nhất bằng nhau, scikit-learn chọn nhãn đứng trước theo thứ tự bảng chữ cái. Với distance, nếu có láng giềng ở khoảng cách 0 thì chỉ các láng giềng đó được tính phiếu. Mỗi dự đoán vì thế được giải thích qua chính các láng giềng đã chọn.')
# 2.3.3 tách thành 2.3.3 và 2.3.4
datchu(P[357],'2.3.3. Cách tìm láng giềng')
muc(P[362],'2.3.4. Không gian khảo sát và quy tắc chọn cấu hình')
doi(366,('Quy tắc này ưu tiên cấu hình ít phụ thuộc vào từng mẫu train hơn khi chất lượng dự đoán tương đương.','Phiếu tự bầu chiếm 1/k số phiếu và làm điểm trên phần train cao hơn điểm kiểm định, nên giữa các cấu hình ngang điểm, bước hai nghiêng về k lớn hơn. Quy tắc này ưu tiên cấu hình ít phụ thuộc vào từng mẫu train.'))
doi(365,('mẫu đó chỉ chiếm một trong k phiếu,','mẫu đó tự bầu cho mình một phiếu trong k phiếu,'))
# 2.5
doi(375,('KNN dùng đủ bảy đặc trưng. Gaussian','Lưới của KNN dùng đủ bảy đặc trưng; việc giảm số đặc trưng được thử riêng (mục 2.5.3). Gaussian'))
q=muc(P[382],'2.5.3. Các thí nghiệm bổ sung cho KNN')
q=them(q,'Ba thí nghiệm bổ sung giúp giải thích kết quả của KNN, đều dùng tập train và năm fold đã chia. Thí nghiệm thứ nhất tách riêng tác động của tối ưu cấu hình và của lựa chọn đặc trưng. Mutual information giữa từng đặc trưng và nhãn được ước lượng trên phần train của mỗi fold, sau đó năm trong bảy đặc trưng có giá trị cao nhất được giữ lại [20]. Số đặc trưng giữ lại được cố định trước ở mức năm. Kết hợp hai cấu hình (ban đầu và được chọn) với hai tập đặc trưng (bảy và năm) tạo thành bốn biến thể để so sánh.')
them(q,'Thí nghiệm thứ hai vẽ đường cong học tập: KNN được huấn luyện với 25%, 50%, 75% và 100% phần train của mỗi fold để xem F1 macro thay đổi theo số mẫu. Thí nghiệm thứ ba đo thời gian fit và truy vấn của ba cách tìm láng giềng ở mục 2.3.3, lấy trung vị của năm lần lặp. Kết quả được trình bày ở các mục 3.4.3–3.4.5.')
doi(386,('mẫu vi phạm bị từ chối kèm thông báo lỗi.','mẫu vi phạm bị từ chối kèm thông báo lỗi. Ô nhập trên giao diện cũng chặn giá trị ngoài miền, chẳng hạn pH lớn hơn 14.'))
anh(P[387],H+'kien_truc_ung_dung.png',13.5)
doi(390,('dùng chung năm fold, đặt','dùng chung năm fold, đặt'),('Với KNN, quy tắc chọn còn ưu tiên cấu hình có chênh lệch train–kiểm định nhỏ.','Với KNN, quy tắc chọn còn ưu tiên cấu hình có chênh lệch train–kiểm định nhỏ, và ba thí nghiệm bổ sung được thiết kế để giải thích kết quả.'))
# ==== CHƯƠNG 3
doi(398,('seed 42; các phép đo thời gian chạy trên một luồng xử lý.','seed 42, trên máy tính AMD Ryzen 7 5800H, RAM 16 GB, Windows 11; các phép đo thời gian chạy trên một luồng xử lý.'))
datchu(P[416],'Tương quan giữa bảy đặc trưng trên tập train của hai bộ được vẽ ở Hình 3.4.')
anh(P[417],H+'tuong_quan_AB.png',15.8); datchu(P[418],'Hình 3.4: Tương quan Pearson giữa các đặc trưng trên tập train A và B')
s=tx(P[425]); j=s.index(' Ba mẫu rice bị KNN'); datchu(P[425],s[:j])
datchu(P[430],'3.2.4. Chất lượng dữ liệu và mức chồng lấn giữa các lớp')
doi(432,('Tính trên toàn bộ mẫu, 22/153 cặp lớp của B (14,38%) có khoảng giá trị giao nhau ở cả bảy đặc trưng, so với 4/231 cặp của A (1,73%).','Mức chồng lấn được đo theo từng cặp lớp: hai lớp giao nhau ở cả bảy đặc trưng khi khoảng từ giá trị nhỏ nhất đến lớn nhất của chúng có phần chung ở mọi đặc trưng. Tính trên toàn bộ mẫu, 22/153 cặp lớp của B (14,38%) thuộc trường hợp này, so với 4/231 cặp của A (1,73%).'))
# 3.3.1
datchu(P[439],'Kết quả của KNN trong mục 3.3 thuộc cấu hình đã chốt bằng kiểm định chéo; quá trình chọn được trình bày ở mục 3.4. Bảng 3.5 tổng hợp kết quả kiểm định chéo và cấu hình được chọn của bốn mô hình trên hai bộ.')
datchu(B['3.5'][0],'Bảng 3.5: Kết quả kiểm định chéo và cấu hình được chọn')
doi(441,('Cột F1 macro tập train là trung bình tính trên phần train của từng fold.','Cột F1 macro phần train là trung bình qua năm fold.'))
doi(444,('Với KNN, nguồn gốc của chênh lệch này được phân tích ở mục 3.4.2.','Với KNN, phần lớn chênh lệch đến từ việc mỗi mẫu train tự bầu cho chính nó, được phân tích ở mục 3.4.2.'))
# 451 (điểm từng fold) và bảng cấu hình KNN về cuối 3.3.1; phần lưới thành 3.3.2
c37,t37=B['3.7']; c38,t38=B['3.8']; t36=B['3.6'][1]
for x in (P[448],P[449],P[450],P[451],c37,t37,P[453],c38,t38): body.remove(x)
z=dua(t36,P[451],c38,t38); z=muc(z,'3.3.2. Ảnh hưởng của siêu tham số ở ba mô hình đối chiếu'); dua(z,P[448],c37,t37,P[453],P[449],P[450])
s=tx(P[448]); j=s.index(' Kiểm định ghép cặp'); datchu(P[448],s[:j])
# 3.3.3
datchu(P[455],'3.3.3. Đánh giá trên tập test và so sánh mô hình')
doi(456,('So với mô hình cơ sở Gaussian NB, F1 macro của KNN thấp hơn 1,38 điểm phần trăm trên A và cao hơn 3,59 điểm trên B.','So với mô hình cơ sở Gaussian NB, F1 macro của KNN thấp hơn 1,38 điểm phần trăm trên A và cao hơn 3,59 điểm trên B; kiểm định chéo cho kết quả cùng chiều, với mức chênh 1,87 điểm ở cả hai bộ.'))
body.remove(P[528])
for i in (525,526,527,529): body.remove(P[i])
san=them(P[459],'Mức sàn khi không dùng thông tin từ đặc trưng là mốc để đọc các điểm trên. Trên tập test A, cả 22 lớp đều có 20 mẫu, nên luôn đoán một lớp chỉ đúng 20/440 mẫu (Accuracy 4,55%, F1 macro 0,40%). Trên tập test B, luôn đoán lớp đông nhất đúng 240/1.988 mẫu (Accuracy 12,07%, F1 macro 1,20%). Cả bốn mô hình đều cao hơn mức này rất nhiều.')
datchu(P[525],'Hình 3.12 đặt cạnh nhau điểm trên phần train, kiểm định chéo và tập test; trục tung bắt đầu từ 90% với A và 60% với B để thấy rõ khác biệt. KNN đứng thứ ba trên tập test của cả hai bộ. Cột phần train cho thấy rõ mức quá khớp của Random Forest trên B.')
dua(san,P[525],P[526],P[527],P[529])
doi(529,('Kiểm định McNemar chính xác cho kết quả cùng chiều.','Khác biệt giữa KNN và từng mô hình trên tập test được kiểm định bằng McNemar chính xác.'))
# 3.3.4
datchu(P[462],'3.3.4. Phân tích lỗi và khả năng tổng quát hóa')
doi(469,('Nhóm banana, coconut và papaya có 114 lỗi, nhóm blackgram, mungbean, chickpea và pigeonpeas có 88 lỗi, cặp muskmelon–watermelon có 36 lỗi; ba nhóm chiếm 238/330 lỗi (72,12%).','Tính riêng lỗi nhầm lẫn giữa các lớp cùng nhóm, nhóm banana, coconut và papaya có 114 lỗi, nhóm blackgram, mungbean, chickpea và pigeonpeas có 88 lỗi, cặp muskmelon–watermelon có 36 lỗi; tổng cộng 238/330 lỗi (72,12%).'))
doi(470,('Random Forest giảm được lỗi ở cả ba nhóm, còn 64, 58 và 30 lỗi.','Random Forest giảm được lỗi nhầm lẫn trong cả ba nhóm, còn 64, 58 và 30 lỗi.'))
for i in (554,555): body.remove(P[i])
s=tx(P[555]); j=s.index(' Học trọng số cho từng'); datchu(P[555],s[:j]); dua(P[470],P[554],P[555])
# 3.4.1
doi(480,('Mức chênh 9,05 điểm phần trăm là dấu hiệu quá khớp, và điểm kiểm định thấp hơn Gaussian NB (76,66%).','Mức chênh 9,05 điểm phần trăm chủ yếu do mỗi mẫu train tự bầu cho chính nó (mục 3.4.2), còn điểm kiểm định thấp hơn Gaussian NB (76,66%).'))
s=tx(P[478]); a=s.index('KNN tối ưu là biến thể'); datchu(P[478],s[:a].replace('gọi là Ban đầu7','gọi là Ban đầu-7')+'KNN tối ưu là cấu hình được chọn theo quy tắc hai bước ở mục 2.3.4, gọi là Điều chỉnh-7; đây cũng là mô hình KNN cuối, dùng trong chương trình minh họa.')
datchu(P[482],'Các lớp chồng lấn là nguồn lỗi thứ hai. Qua kiểm định chéo trên B, Ban đầu-7 dự đoán sai 1.687/7.952 mẫu, trong đó 1.467 lỗi (86,96%) thuộc 22 cặp lớp giao nhau ở cả bảy đặc trưng (mục 3.2.4). Các hạn chế trên và giải pháp tương ứng được liệt kê trong Bảng 3.14.')
R14=B['3.14'][1].findall(qn('w:tr'))
setc(cells(R14[1])[1],'Trên B, F1 macro trung bình của các cấu hình được xét là 68,60% khi giữ thang gốc, 73,59% với StandardScaler (cách Ban đầu-7 đang dùng) và 75,48% với MinMaxScaler')
setc(cells(R14[4])[1],'1.467/1.687 lỗi kiểm định chéo của Ban đầu-7 trên B thuộc các cặp lớp chồng lấn; F1 macro (74,44%) thấp hơn Accuracy (78,79%)')
# 3.4.2
doi(486,('k nêu bốn giá trị tiêu biểu.','k nêu bốn giá trị tiêu biểu. Mỗi cột lấy giá trị cao nhất riêng, nên cột cuối có thể khác trung bình cộng của hai cột A và B.'))
doi(489,('hơn cấu hình được chọn 0,45 điểm.','hơn cấu hình được chọn 0,45 điểm và có độ lệch chuẩn nhỏ hơn (0,35% so với 0,95% trên A, 0,98% so với 2,14% trên B).'),('Đây là phần điểm mà nhóm đánh đổi để giữ tiêu chí này.','Đây là phần điểm và độ ổn định mà nhóm đánh đổi để giữ tiêu chí này.'))
doi(493,('hiệu giữa điểm tập train và điểm kiểm định chéo','hiệu giữa điểm phần train và điểm kiểm định chéo'))
doi(496,('Cột “bỏ phiếu tự bầu”','Cột “đã loại phiếu tự bầu”'))
doi(507,('được so sánh trên cùng năm fold; biến thể có F1 macro trung bình trên A và B cao nhất được chọn làm KNN tối ưu.','được so sánh trên cùng năm fold để đo riêng tác động của tối ưu cấu hình và của lựa chọn đặc trưng.'))
doi(512,('nên KNN tối ưu sử dụng đủ bảy đặc trưng.','nên KNN tối ưu giữ đủ bảy đặc trưng.'))
# 3.4.5
doi(522,('Kết quả phù hợp với phân tích ở mục 2.3.3, và KD-Tree được giữ cho mô hình cuối.','Mức lợi này thấp hơn ước lượng O(d·log n) ở mục 2.3.3, vì mỗi truy vấn vẫn phải tính khoảng cách tới khoảng một phần ba số mẫu train (33,9% trên A, 29,8% trên B). Thời gian dựng KD-Tree và Ball-Tree gần nhau ở cỡ dữ liệu này. KD-Tree được giữ cho mô hình cuối.'))
# 3.4.6
datchu(P[523],'3.4.6. Lựa chọn mô hình cuối')
doi(531,('Lựa chọn mô hình cuối cân nhắc năm yếu tố.','Lựa chọn mô hình cuối cân nhắc bốn yếu tố.'),(' Về chênh lệch train–kiểm định trên B, KNN ở mức 4,05 điểm phần trăm, thấp hơn nhiều so với 12,66 điểm của Random Forest.',''),
 ('Về thời gian huấn luyện mỗi fold, Random Forest cần khoảng 587 ms trên A và 2.952 ms trên B, còn KNN khoảng 6 ms và 13 ms.','Về thời gian, KNN huấn luyện nhanh hơn nhiều: khoảng 6 ms mỗi fold trên A và 13 ms trên B, so với 587 ms và 2.952 ms của Random Forest. Khi dự đoán phần kiểm định, lợi thế này mất đi: KNN cần khoảng 19 ms và 81 ms, Random Forest 23 ms và 72 ms.'))
body.remove(P[530])
# 3.5
datchu(P[541],'Ứng dụng web được xây dựng bằng Streamlit theo thiết kế ở mục 2.6. Người dùng chọn bộ A hoặc B rồi nhập bảy chỉ số, hoặc tạo mẫu bằng một trong ba cách: dùng mẫu ví dụ của notebook, lấy ngẫu nhiên một bản ghi trong tập test, hoặc sinh từng giá trị ngẫu nhiên trong khoảng giá trị của tập train. Hình 3.13 minh họa giao diện với mẫu ví dụ trên B.')
datchu(P[542],'Mỗi cây được gợi ý kèm số láng giềng bỏ phiếu. Với mẫu lấy từ tập test, nhãn thật được hiển thị để đối chiếu đúng hoặc sai. Một tab riêng trình bày cấu hình KNN tối ưu và các chỉ số kiểm định chéo và test đã lưu.')
S_=sys.argv[1]; TA=(757,1475)
from PIL import Image
i=Image.open(S_+'/vd_B.png'); i.crop((0,2*438,1440,2*1146)).save(H+'giao_dien_B.png')
i=Image.open(S_+'/test_A.png'); i.crop((0,2*TA[0],i.width,2*TA[1])).save(H+'ket_qua_test_A.png')
anh(P[544],H+'giao_dien_B.png',12.5); anh(P[546],H+'ket_qua_test_A.png',12.5)
body.remove(P[543]); P[545].addnext(P[543])
t23=B['3.23'][1]
bang(t23,[['Mẫu ví dụ trên B','Chọn bộ B, bấm Mẫu ví dụ','maize 8/15 và rice 7/15 láng giềng bỏ phiếu, trùng notebook'],
['Mẫu lấy từ tập test trên A và B','Bấm Mẫu thật từ tập test','Hiển thị nhãn thật và kết quả đúng/sai; mẫu ở Hình 3.14 cho rice 9/15, đúng nhãn thật'],
['Giá trị ngoài khoảng train trên A','Nhập lượng mưa 900 mm','Cảnh báo lượng mưa nằm ngoài khoảng train [20,21; 298,56]'],
['Giá trị ngoài miền hợp lệ','Nhập pH 20','Ô nhập báo giá trị phải nhỏ hơn hoặc bằng 14, không nhận giá trị mới'],
['Hai cây đồng phiếu trên B','Nhập N 154,27; P 45,64; K 130,66; 26,31 °C; độ ẩm 74,88%; pH 6,36; lượng mưa 117,77 mm','coconut 5/15 và papaya 5/15, kèm cảnh báo có nhãn đồng điểm'],
['Mẫu ngẫu nhiên trong khoảng trên A','Bấm Ngẫu nhiên trong khoảng','Sinh mẫu hợp lệ và trả kết quả bình thường']])
doi(550,('Cả bốn trường hợp','Cả sáu trường hợp'))
# 3.6.1
datchu(P[553],'Hai bộ dữ liệu đánh giá các mô hình ở hai mức khó khác nhau. Trên A, các lớp tách rõ nên cả bốn mô hình đạt F1 macro trên 96% ở tập test, và mô hình cao nhất chỉ hơn mô hình thấp nhất 3,15 điểm phần trăm. Trên B, các lớp chồng lấn và lệch số mẫu làm khoảng cách này lên 12,25 điểm, nên bộ B phân biệt chất lượng các mô hình rõ hơn.')
P[553].addnext(P[530]); doi(530,('Nhóm đưa ra ba cách giải thích.','Nhóm đưa ra ba cách giải thích cho chênh lệch giữa KNN và ba mô hình đối chiếu.'))
them(P[530],'Tối ưu k, khoảng cách và thang đo đã nâng F1 macro kiểm định của KNN trên B thêm 4,08 điểm, nhưng mô hình vẫn cộng chênh lệch của bảy đặc trưng với trọng số như nhau. Hai hướng khắc phục tiếp theo là học trọng số cho từng đặc trưng và bổ sung đặc trưng mới như loại đất hoặc mùa vụ, hai cột có sẵn trong tệp gốc của B.')
# 3.7
doi(560,('và thấp hơn hai mô hình cây trên B.','và thấp hơn hai mô hình cây trên B. Khi kiểm định trên những huyện chưa gặp, F1 macro của KNN trên B còn 73,98%.'))
# ---- H7, H1, T6: tiêu đề cột
for k in ('3.5','3.16','3.18','3.20'):
    for c in cells(B[k][1].find(qn('w:tr'))):
        if 'tập train' in tx(c): thay(c,'tập train','phần train')
c=[c for c in cells(B['3.16'][1].find(qn('w:tr'))) if 'tự bầu' in tx(c)][0]; thay(c,'bỏ phiếu tự bầu','đã loại phiếu tự bầu')
r=B['3.10'][1].findall(qn('w:tr'))
for c in cells(r[0])[2:]: setc(c,tx(c)+' (%)')
for q in r[1:]:
    for c in cells(q)[2:]:
        if '%' in tx(c): thay(c,'%','')
# ---- T1: bỏ thụt lề, giãn dòng riêng; T7: căn giữa ô theo chiều dọc
a=list(body).index(P[315]); z=list(body).index(P[561]); n=0
for e in list(body)[a:z]:
    if e.tag==qn('w:tbl'):
        for pr in e.iter(qn('w:tcPr')):
            v=pr.find(qn('w:vAlign'))
            if v is None: v=OxmlElement('w:vAlign'); pr.append(v)
            v.set(qn('w:val'),'center')
    elif sty(e)=='NoiDung' and len(tx(e))>60:
        pr=e.find(qn('w:pPr'))
        for x in ('spacing','ind'):
            y=pr.find(qn('w:'+x))
            if y is not None: pr.remove(y); n+=1
print('bo dinh dang rieng',n)
exec(open(G+'backups/lan_10_sua_c23/sua2.py',encoding='utf8').read())
exec(open(G+'backups/lan_10_sua_c23/dan_trang.py',encoding='utf8').read())
# ---- đánh lại số bảng, hình theo thứ tự xuất hiện
mp={}
for l,st in (('Hình','HinhAnh'),('Bảng','BangBieu')):
    dem={}
    for e in body:
        if e.tag==qn('w:p') and sty(e)==st and not mucluc(e):
            c,s=re.match(l+r' ([\dA-C]+)\.(\d+)',tx(e)).groups(); dem[c]=dem.get(c,0)+1; mp[f'{l} {c}.{s}']=f'{l} {c}.{dem[c]}'
print('doi so',{k:v for k,v in mp.items() if k!=v})
RX=re.compile(r'(?:Hình|Bảng) [\dA-C]+\.\d+')
for e in body:
    if mucluc(e): continue
    for p in e.iter(qn('w:p')):
        A=len(RX.findall(tx(p))); B_=0
        for t in p.iter(qn('w:t')):
            B_+=len(RX.findall(t.text or '')); t.text=RX.sub(lambda m:mp[m.group()],t.text or '')
        assert A==B_,tx(p)[:80]
# ---- kiểm đề mục, tham chiếu
dm=[tx(e).split(' ')[0].rstrip('.') for e in body if e.tag==qn('w:p') and re.match('Heading[23]',sty(e))]
full=' '.join(tx(e) for e in body if not mucluc(e)); print('muc khong co dich',sorted(set(re.findall(r'mục (\d(?:\.\d)+)',full))-set(dm)))
print('de muc',[tx(e) for e in body if e.tag==qn('w:p') and re.match('Heading[23]',sty(e)) and tx(e)[:2] in('2.','3.')])
ct=re.findall(r'\((\d\.\d+)\)',full); print('cong thuc c2',sorted({x for x in ct if x[0]=='2'}))
d.save(RA); print('da ghi')
