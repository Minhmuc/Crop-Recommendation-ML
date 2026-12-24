"""Dựng baocaoML-v1.docx từ nhom08ML.docx theo danh sách người dùng duyệt 24/12/2026. Không sửa bản gốc.
Chạy từ gốc repo: python docs/scripts_bao_cao/nhom08ML/sua_v1.py <tệp ra.docx>"""
import sys,re,copy
src=open('docs/scripts_bao_cao/nhom08ML/sua_c23/tv.py',encoding='utf-8').read()
assert src.count("'backups/lan_10_sua_c23/nhom08ML.docx'")==1
exec(src.replace("'backups/lan_10_sua_c23/nhom08ML.docx'","'backups/baocaoML_v1_20261224/nhom08ML.docx'"))
B=list(body)
def doi(i,dau,moi): assert tx(B[i]).startswith(dau),(i,tx(B[i])[:60]); datchu(B[i],moi)
def rep(i,cu,moi): assert tx(B[i]).count(cu)==1,(i,cu,tx(B[i]).count(cu)); thay(B[i],cu,moi,1)
# 1. Tên mục
for i,cu,moi in ((226,'1.3. Tiền xử lý và biểu diễn đặc trưng','1.3. Khái niệm và kỹ thuật tiền xử lý dữ liệu'),
 (227,'1.3.1. Kiểm tra chất lượng dữ liệu','1.3.1. Các vấn đề về chất lượng dữ liệu'),
 (248,'1.3.4. Lựa chọn đặc trưng và kiểm soát rò rỉ','1.3.4. Khái niệm lựa chọn đặc trưng và rò rỉ dữ liệu'),
 (259,'1.4. Quá trình học và khả năng tổng quát hóa','1.4. Nguyên lý học từ dữ liệu và khả năng tổng quát hóa'),
 (276,'1.5. Các mô hình phân loại sử dụng','1.5. Nguyên lý của ba mô hình phân loại đối chiếu'),
 (300,'1.6. Đánh giá mô hình phân loại','1.6. Cơ sở đánh giá mô hình phân loại'),
 (310,'1.6.2. Chia dữ liệu đánh giá và lựa chọn cấu hình','1.6.2. Kiểm định chéo và tìm kiếm lưới'),
 (319,'1.7. Quy trình học máy và khả năng tái lập','1.7. Khái quát về quy trình học máy'),
 (421,'3.1.2. Môi trường thực nghiệm và khả năng tái lập','3.1.2. Môi trường thực nghiệm')): assert tx(B[i])==cu,(i,tx(B[i])); doi(i,cu,moi)
# 2. Câu chữ Chương 1
rep(299,' Đề tài đánh giá Random Forest trên cùng năm fold như các mô hình khác để kết quả so sánh được với nhau.','')
rep(321,'Tái lập thí nghiệm đòi hỏi lưu dữ liệu','Để chạy lại thí nghiệm và thu được kết quả tương đương, cần lưu dữ liệu'); rep(321,'cố định hạt giống','cố định seed')
rep(324,'yêu cầu tái lập thí nghiệm','yêu cầu chạy lại thí nghiệm')
# 3. Bảng 2.5
rep(389,'Vai trò và lưới tham số của ba mô hình đối chiếu nằm ở Bảng 2.5.','Các siêu tham số được thử của ba mô hình đối chiếu nằm ở Bảng 2.5.')
i=next(k for k in range(385,389) if 'Lưới chỉ thay đổi var_smoothing [6].' in tx(B[k])); rep(i,'Lưới chỉ thay đổi var_smoothing [6].','Lưới chỉ thay đổi var_smoothing [6]. Dữ liệu đầu vào của Gaussian NB được chuẩn hóa bằng StandardScaler.')
doi(390,'Bảng 2.5:','Bảng 2.5: Các siêu tham số được thử của mô hình đối chiếu')
D,F='Decision Tree','Random Forest'
bang(B[391],[['Gaussian NB','var_smoothing','Mức làm trơn phương sai','10⁻¹¹; 10⁻⁹; 10⁻⁷','3'],
 [D,'max_depth','Độ sâu tối đa của cây','5; 10; không giới hạn','3 × 2 = 6'],[D,'min_samples_leaf','Số mẫu tối thiểu ở mỗi lá','1; 3','3 × 2 = 6'],
 [F,'max_depth','Độ sâu tối đa của mỗi cây','10; không giới hạn','2 × 2 = 4'],[F,'min_samples_leaf','Số mẫu tối thiểu ở mỗi lá','1; 2','2 × 2 = 4']],
 dau=['Mô hình','Siêu tham số','Ý nghĩa','Giá trị thử','Số cấu hình'],gop=(0,4),w=[1500,2130,2020,2321,1100])
# 4. Hình 3.2, 3.3
rep(430,'Hình 3.2 và Hình 3.3 minh họa phân bố các đặc trưng trên tập train A.','Hình 3.2 và Hình 3.3 vẽ phân bố bảy đặc trưng trên tập train của A và B.')
anh(B[433],H+'phan_bo_A.png',15); doi(434,'Hình 3.2:','Hình 3.2: Phân bố bảy đặc trưng trên tập train A')
rep(438,' (Hình 3.3)',''); a=tx(B[435]).strip(); assert a.startswith('N và P có'); datchu(B[435],'Trên A, '+a+' '+tx(B[438]).strip()); body.remove(B[438])
anh(B[436],H+'phan_bo_B.png',15); doi(437,'Hình 3.3:','Hình 3.3: Phân bố bảy đặc trưng trên tập train B')
rep(439,'Trên B, N và K trải rộng','Trên B (Hình 3.3), N và K trải rộng')
B[432].addnext(B[435]); B[434].addnext(B[439])  # chữ xen giữa Bảng 3.2, Hình 3.2 và Hình 3.3
# 5. Bảng 3.6
doi(473,'Bảng 3.6 ghi đủ','Bảng 3.6 ghi đủ bốn chỉ số của kiểm định chéo, lấy trung bình qua năm fold. Trong mỗi ô, số trước là điểm trên phần train, số sau là điểm trên phần kiểm định.')
doi(475,'Bảng 3.6:','Bảng 3.6: Bốn chỉ số trung bình qua năm fold trên phần train và phần kiểm định')
for c in cells(B[476].find(qn('w:tr')))[2:]:
    p=c.find(qn('w:p')); r=copy.deepcopy(p.find(qn('w:r'))); pr=r.find(qn('w:rPr')); pr.remove(pr.find(qn('w:b'))); pr.find(qn('w:sz')).set(qn('w:val'),'20')
    t=r.find(qn('w:t')); t.text='Train\u00a0/\u00a0Kiểm\u00a0định'; t.addprevious(OxmlElement('w:br')); p.append(r)
# 6. Mục 3.3.4
s=tx(B[503]).strip(); k=s.index('Với Decision Tree, 8/16'); tren,con=s[:k].strip(),s[k:]
datchu(B[503],con.replace('Với Decision Tree, 8/16 lỗi','Với Decision Tree trên A, 8/16 lỗi',1)); sau(B[506],B[503],tren)
for x in B[505].iter():
    if x.tag.endswith('}extent') or (x.tag.endswith('}ext') and x.get('cx')): x.set('cx',str(int(Cm(10.6)))); x.set('cy',str(int(Cm(10.6))))
w=[567,2500,1450,1655,1450,1450]; rong(B[508],w)
B[509].addnext(B[513]); B[513].addnext(B[514])
rep(515,'được chia lại theo 31 huyện như mô tả ở mục 2.5.2, giữ nguyên','được chia lại theo 31 huyện, sao cho mọi mẫu của một huyện nằm trong cùng một fold (mục 2.5.2), giữ nguyên')
# 7. Bảng 3.15
doi(531,'Không gian 162 cấu hình','Nhóm chấm điểm đủ 162 cấu hình ở Bảng 2.4, mỗi cấu hình là một tổ hợp của bốn yếu tố: số láng giềng k, khoảng cách, trọng số và thang đo. Điểm của một cấu hình là F1 macro trung bình qua năm fold. Bảng 3.15 tóm tắt kết quả theo từng yếu tố: mỗi dòng giữ cố định một giá trị, chẳng hạn k = 5, rồi lấy điểm cao nhất trong các cấu hình được xét chọn có giá trị đó. Với k, bảng trình bày bốn giá trị tiêu biểu. Điểm cao nhất được lấy riêng ở từng cột, nên cột cuối có thể khác trung bình cộng của hai cột A và B. Hai dòng trọng số so sánh trên cùng cấu hình được chọn.')
doi(532,'Bảng 3.15:','Bảng 3.15: F1 macro (%) kiểm định chéo cao nhất của các cấu hình KNN, xét theo từng yếu tố')
# 8. Bỏ Bảng 3.19, đánh số lại
rep(556,'(Bảng 3.18, Bảng 3.19)','(Bảng 3.18)'); assert tx(B[559]).startswith('Bảng 3.19:') and tx(B[560]).startswith('Thay đổi'); body.remove(B[559]); body.remove(B[560])
for n in range(20,25):
    for e in body.iter(qn('w:p')):
        if f'Bảng 3.{n}' in tx(e): thay(e,f'Bảng 3.{n}',f'Bảng 3.{n-1}')
# 9. Bảng B.1
q=[p for p in B[640].iter(qn('w:p')) if 'đề mục ở Chương 2 và Chương 3' in tx(p)]; q=q[:1]; thay(q[0],'đề mục ở Chương 2 và Chương 3','đề mục ở Chương 2 và Chương 3, một số câu ở Chương 1, Kết luận và danh mục tài liệu tham khảo',1)
# 10. Thu giãn chữ 0,2 pt ở hai đoạn mục 1.7 có dòng cuối chỉ một từ, để mục 1.8 không tràn hai dòng sang trang mới
for e in (B[321],B[322]):
    for r in e.findall(qn('w:r')):
        pr=r.find(qn('w:rPr'))
        if pr is None: pr=OxmlElement('w:rPr'); r.insert(0,pr)
        assert len(pr)==0,'run có định dạng riêng'
        x=OxmlElement('w:spacing'); x.set(qn('w:val'),'-4'); pr.append(x)
# 11. Đưa Hình 3.13 lên ngay sau đoạn dẫn để tr. 64 không trống
k=next(i for i,e in enumerate(B) if tx(e).startswith('Ứng dụng web được xây dựng bằng Streamlit')); h=next(i for i,e in enumerate(B) if tx(e).startswith('Hình 3.13:') and i>400)
assert list(B[h-1].iter(qn('w:drawing'))) and k<h-1; B[k].addnext(B[h-1]); B[h-1].addnext(B[h])
# 12. Thu hai hình và chia lại cột Bảng 3.22 (cũ 3.23) để không để trống nửa trang
def thu(ten,k):
    i=next(i for i,e in enumerate(B) if tx(e).startswith(ten) and i>400); z=[x for x in B[i-1].iter() if x.tag.endswith('}extent') or (x.tag.endswith('}ext') and x.get('cx'))]; assert z
    print(ten,'cm',[round(int(z[0].get(a))/360000,2) for a in ('cx','cy')],'x',k)
    for x in z:
        for a in ('cx','cy'): x.set(a,str(int(int(x.get(a))*k)))
thu('Hình 3.6:',0.9); rong(B[597],[2212,2750,4100])
for x in B[597].iter(qn('w:spacing')):
    if x.get(qn('w:before'))=='60': x.set(qn('w:before'),'40'); x.set(qn('w:after'),'40')
for x in list(B[597].findall(qn('w:tr'))[-1].iter(qn('w:keepNext'))): x.getparent().remove(x)
# 13. Tách Bảng 3.19 và Hình 3.12 đang dính nhau: đưa hai câu cuối của đoạn nhận xét A xuống giữa
e=next(e for e in B if tx(e).startswith('Khung trái của Hình 3.12')); s=tx(e).strip(); k=s.index('Ở 352 mẫu, mỗi lớp'); assert B[567].tag==qn('w:tbl')
datchu(e,s[:k].strip()); sau(B[567],e,'Trên A, ở 352 mẫu, mỗi lớp'+s[k+len('Ở 352 mẫu, mỗi lớp'):]); thu('Hình 3.12:',0.9)
# 14. Bảy chỗ câu chữ (24/12/2026)
def r1(cu,moi):
    L=[e for e in body.iter(qn('w:p')) if cu in tx(e)]; assert len(L)==1 and tx(L[0]).count(cu)==1,(cu,len(L)); thay(L[0],cu,moi,1)
r1('đặt biến đổi thang đo trong chuỗi xử lý và chọn một cấu hình chung','đặt biến đổi thang đo trong chuỗi xử lý (với KNN và Gaussian NB) và chọn một cấu hình chung')
r1('so với một cây quyết định. Các siêu tham số','so với một cây quyết định. Decision Tree và Random Forest dùng giá trị gốc của các đặc trưng. Các siêu tham số')
r1('Ở cấu hình ban đầu, chênh lệch train–kiểm định là 1,08','Ở cấu hình ban đầu, chênh lệch train–kiểm định trên A là 1,08')
r1('Hạn chế này liên quan trực tiếp tới số láng giềng.','Chênh lệch train–kiểm định liên quan trực tiếp tới số láng giềng.')
o=[c for c in B[528].iter(qn('w:tc')) if '74,44%' in tx(c) and 'Ban đầu' in tx(c) and 'Gaussian NB' in tx(c)]; assert len(o)==1,len(o); setc(o[0],'Trên B, chênh lệch train–kiểm định của Ban đầu-7 là 9,05 điểm phần trăm')
r1('chủ yếu đến từ việc đổi khoảng cách và thang đo.','chủ yếu đến từ việc đổi khoảng cách và thang đo. Điểm train trên B chỉ đạt 82,58%, nên hạn chế chính trên bộ này là các lớp chồng lấn.')
r1('Giá trị p được tính theo dạng chính xác ở công thức (1.16) [11].','Giá trị p được tính theo dạng chính xác ở công thức (1.16) [11]. Với sáu phép so sánh, ngưỡng ý nghĩa theo hiệu chỉnh Bonferroni là 0,05/6 ≈ 0,0083.')
r1('hai cấu hình (ban đầu và được chọn)','hai cấu hình (ban đầu: StandardScaler, k = 5, Euclidean; và được chọn)')
r1('tỷ lệ phiếu của lớp A và lớp B lần lượt là 0,6 và 0,4.','tỷ lệ phiếu của lớp A và lớp B lần lượt là 0,6 và 0,4. Lớp A và lớp B ở đây là hai lớp minh họa, khác với bộ A và bộ B.')
i=next(i for i,e in enumerate(B) if tx(e).startswith('Hình 2.3:') and i>340)  # phóng Hình 2.3 để mục 2.7 sang trọn trang sau
for x in B[i-1].iter():
    if x.tag.endswith('}extent') or (x.tag.endswith('}ext') and x.get('cx')):
        for a in ('cx','cy'): x.set(a,str(int(int(x.get(a))*1.15)))
print('Hình 2.3 rộng cm',[round(int(x.get('cx'))/360000,1) for x in B[i-1].iter() if x.tag.endswith('}extent')])
d.save(sys.argv[1]); print('đã lưu',sys.argv[1])
