# chỉnh vị trí hình, bảng để bớt trang trống (lời dẫn đứng trước hình, bảng)
def truoc(m,*es):
    for e in es: m.addprevious(e)
truoc(P[348],P[351],P[350])                 # Hình 2.1
truoc(P[364],P[365])                        # Bảng 2.4
truoc(B['3.7'][0],P[449],P[450])            # Bảng ba mô hình đối chiếu
def co(e,cm):                               # đổi bề rộng ảnh, giữ tỷ lệ
    ex=[x for x in e.iter() if x.tag.endswith('}extent') or x.tag.endswith('}ext') and x.get('cx')]
    w=int(Cm(cm)); h=int(int(ex[0].get('cy'))*w/int(ex[0].get('cx')))
    for x in ex: x.set('cx',str(w)); x.set('cy',str(h))
co(P[428],12.5)
rong(B['3.14'][1],[1900,3271,2300,1600])
P[429].addnext(P[427])                      # Hình 3.6 đứng ngay sau đoạn dẫn
truoc(P[526],P[529])                        # Hình so sánh ba mức điểm
kt=next(e for e in P if tx(e).startswith('Khung trái của Hình')); truoc(B['3.20'][0],kt)
truoc(P[544],P[543]); co(P[544],10.8); co(P[546],12.3)
truoc(B['3.16'][0],tim('So với mô hình ban đầu, cấu hình được chọn'))
truoc(B['3.18'][0],tim('Tối ưu cấu hình là thay đổi có đóng góp'))
rong(B['3.22'][1],[3500,5571]); rong(B['3.5'][1],[560,1650,1500,1500,1400,2461])
thay(tim('Đề tài nghiên cứu phương pháp KNN'),'Hiệu quả trên đồng ruộng thực tế cần được đánh giá bằng dữ liệu thu tại thực địa.','Hiệu quả trên đồng ruộng cần được đánh giá bằng dữ liệu thực địa.')
n=0                                          # hàng cuối bảng không dính với đề mục sau
for t in list(body)[a:z]:
    if t.tag==qn('w:tbl'):
        for k in list(t.findall(qn('w:tr'))[-1].iter(qn('w:keepNext'))): k.getparent().remove(k); n+=1
print('bo keepNext hang cuoi',n)
setc(cells(B['3.22'][1].findall(qn('w:tr'))[1])[1],'Biến đổi thang đo, chọn đặc trưng (nếu có) và KNN, đã fit trên toàn bộ tập train')
co(P[387],12.4); co(P[428],11.8)
h35=next(e for e in P if sty(e)=='HinhAnh' and tx(e).startswith('Hình 3.5')).getprevious()
co(h35,int(next(x for x in h35.iter() if x.tag.endswith('}extent')).get('cx'))/360000*0.95)
thay(P[390],', và ba thí nghiệm bổ sung được thiết kế để giải thích kết quả.','.')
co(P[417],14.3)
