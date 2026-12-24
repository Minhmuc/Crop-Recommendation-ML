import html
F='fontFamily=Times New Roman;'; B='rounded=1;arcSize=10;whiteSpace=wrap;html=1;strokeColor=#222222;fontSize=20;'+F
N=[('actor','Người dùng','shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;outlineConnect=0;fontSize=20;strokeColor=#222222;'+F,(22,120,36,68)),
('ui','Giao diện web (Streamlit)','G',(105,10,280,500)),('core','Phần xử lý','G',(475,10,280,500)),
('u1','Chọn bộ dữ liệu A hoặc B',B+'fillColor=#FFFFFF;',(118,50,254,44)),
('u2','Nhập 7 chỉ số hoặc<br>tạo mẫu: mẫu ví dụ,<br>mẫu từ tập test, ngẫu nhiên<br>trong khoảng train',B+'fillColor=#FFFFFF;',(118,125,254,112)),
('u3','Hiển thị kết quả: top-3 cây<br>có phiếu, bảng láng giềng<br>gần nhất, nhãn thật (mẫu<br>test), cảnh báo, lỗi',B+'fillColor=#EEF2F7;',(118,384,254,112)),
('c1','Kiểm tra đầu vào: đủ 7<br>trường, miền giá trị hợp lệ;<br>sai thì báo lỗi',B+'fillColor=#FFFFFF;',(488,137,254,88)),
('c2','Nạp gói mô hình KNN của bộ<br>đã chọn; giá trị ngoài<br>khoảng train thì cảnh báo',B+'fillColor=#FFFFFF;',(488,264,254,88)),
('c3','Tính điểm theo lớp<br>(tỷ lệ phiếu) và tìm các láng<br>giềng gần nhất trong tập train',B+'fillColor=#EEF2F7;',(488,396,254,88)),
('store','<b>Gói mô hình đã lưu</b> (bộ A, bộ B):<br>chuỗi xử lý KNN tối ưu đã fit, đặc trưng,<br>nhãn, khoảng giá trị train','shape=cylinder3;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;size=12;fillColor=#FFFFFF;strokeColor=#222222;fontSize=20;'+F,(350,532,405,112))]
GR='rounded=1;arcSize=4;whiteSpace=wrap;html=1;fillColor=#F7F9FC;strokeColor=#555555;dashed=1;dashPattern=6 4;verticalAlign=top;fontSize=20;fontStyle=1;spacingTop=2;'+F
E_='edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;endFill=1;strokeColor=#222222;strokeWidth=1.4;fontSize=19;fontStyle=2;labelBackgroundColor=none;'+F
def q(a,b,c,d): return f'exitX={a};exitY={b};exitDx=0;exitDy=0;entryX={c};entryY={d};entryDx=0;entryDy=0;'
E=[('e1','actor','u1','',q(1,.25,0,.5),'',None),('e2','u1','u2','',q(.5,1,.5,0),'',None),
('e3','u2','c1','7 chỉ số',q(1,.5,0,.5)+'verticalAlign=bottom;','',None),('e4','c1','c2','hợp lệ',q(.5,1,.5,0)+'align=left;spacingLeft=6;','',None),
('e5','store','c2','đọc',q(1,.5,1,.5)+'exitPerimeter=0;dashed=1;verticalAlign=middle;align=left;spacingLeft=4;','',(782,None)),
('e6','c2','c3','',q(.5,1,.5,0),'',None),('e7','c3','u3','kết quả',q(0,.5,1,.5)+'verticalAlign=bottom;','',None)]
o=['<mxfile host="app.diagrams.net"><diagram name="Hinh 2.3" id="h23"><mxGraphModel dx="900" dy="700" grid="0" page="0" math="0" shadow="0"><root><mxCell id="0" /><mxCell id="1" parent="0" />']
for i,v,s,(x,y,w,h) in N: o.append(f'<mxCell id="{i}" value="{html.escape(v)}" style="{GR if s=="G" else s}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry" /></mxCell>')
for i,a,b,v,s,_,p in E:
    pt='' if p is None else f'<Array as="points"><mxPoint x="{p[0]}" y="588" /><mxPoint x="{p[0]}" y="308" /></Array>'
    o.append(f'<mxCell id="{i}" value="{v}" style="{E_+s}" edge="1" parent="1" source="{a}" target="{b}"><mxGeometry relative="1" as="geometry">{pt}</mxGeometry></mxCell>')
o.append('</root></mxGraphModel></diagram></mxfile>')
open('docs/hinh_bao_cao/nhom08ML/kien_truc_ung_dung.drawio','w',encoding='utf-8',newline='\n').write('\n'.join(o))
