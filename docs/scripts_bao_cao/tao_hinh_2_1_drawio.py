"""Sinh file draw.io cho Hình 2.1 (minh họa KNN, k = 5, trọng số đồng đều) — ví dụ hình học tự xây dựng.
Chạy: python tao_hinh_2_1_drawio.py <đường dẫn .drawio>; sau đó xuất PNG bằng draw.io desktop (--export)."""
import math, sys
from xml.sax.saxutils import escape

out = sys.argv[1]
S, X0, Y0 = 50, 70, 450                    # 1 đơn vị = 50 px, gốc tọa độ
px = lambda x, y: (X0 + S * x, Y0 - S * y)
A = [(1, 1), (1.6, 6), (2.9, 4.1), (3.1, 3.0), (3.8, 3.4)]
B = [(6.3, 5.6), (6.6, 1.2), (5.2, 3.0), (4.2, 2.3)]
new = (3.5, 3.0)
d = lambda p: math.dist(p, new)
chosen = sorted(A + B, key=d)[:5]
assert sum(p in A for p in chosen) == 3 and sum(p in B for p in chosen) == 2

cells, n = [], [2]
FONT = 'fontFamily=Times New Roman;'
def cid():
    n[0] += 1; return f'c{n[0]}'
def vertex(x, y, w, h, style, value=''):
    cells.append(f'<mxCell id="{cid()}" value="{escape(value, {chr(34): "&quot;"})}" style="{style}" vertex="1" parent="1">'
                 f'<mxGeometry x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" as="geometry"/></mxCell>')
def line(p, q, style):
    cells.append(f'<mxCell id="{cid()}" style="{style}" edge="1" parent="1"><mxGeometry relative="1" as="geometry">'
                 f'<mxPoint x="{p[0]:.1f}" y="{p[1]:.1f}" as="sourcePoint"/><mxPoint x="{q[0]:.1f}" y="{q[1]:.1f}" as="targetPoint"/>'
                 f'</mxGeometry></mxCell>')
def text(x, y, w, h, value, size=14, extra=''):
    vertex(x, y, w, h, f'text;html=1;{FONT}fontSize={size};strokeColor=none;fillColor=none;{extra}', value)

# lưới, trục, nhãn
for v in range(0, 9, 2):
    if v:
        line(px(v, 0), px(v, 8), 'endArrow=none;strokeColor=#E3E3E3;strokeWidth=1;')
        line(px(0, v), px(8, v), 'endArrow=none;strokeColor=#E3E3E3;strokeWidth=1;')
    text(px(v, 0)[0] - 15, Y0 + 6, 30, 20, str(v), 13, 'align=center;')
    text(X0 - 34, px(0, v)[1] - 10, 26, 20, str(v), 13, 'align=right;')
line(px(0, 0), px(8.3, 0), 'endArrow=block;endFill=1;strokeColor=#222222;strokeWidth=1.3;')
line(px(0, 0), px(0, 8.3), 'endArrow=block;endFill=1;strokeColor=#222222;strokeWidth=1.3;')
text(X0 + 100, Y0 + 28, 230, 22, 'Đặc trưng 1 đã chuẩn hóa', 14, 'align=center;')
text(X0 + 8, px(0, 8.3)[1] - 4, 220, 22, 'Đặc trưng 2 đã chuẩn hóa', 14, 'align=left;')
text(X0 + 60, 2, 300, 26, '<b>Chọn 5 láng giềng gần nhất</b>', 16, 'align=center;')

# đường nối mẫu mới với 5 láng giềng
for p in chosen:
    line(px(*new), px(*p), 'endArrow=none;strokeColor=#7A7A7A;strokeWidth=1.3;')
# vòng đánh dấu láng giềng được chọn
for p in chosen:
    x, y = px(*p); vertex(x - 15, y - 15, 30, 30, 'ellipse;whiteSpace=wrap;html=1;fillColor=none;strokeColor=#222222;strokeWidth=1.3;')
for p in A:
    x, y = px(*p); vertex(x - 9, y - 9, 18, 18, 'ellipse;whiteSpace=wrap;html=1;fillColor=#2C6B8E;strokeColor=#1A1A1A;')
for p in B:
    x, y = px(*p); vertex(x - 10, y - 10, 20, 18, 'triangle;direction=north;whiteSpace=wrap;html=1;fillColor=#C0702A;strokeColor=#1A1A1A;')
x, y = px(*new); vertex(x - 7, y - 7, 14, 14, 'rounded=0;whiteSpace=wrap;html=1;fillColor=#000000;strokeColor=#000000;')
text(x - 92, y + 16, 80, 20, 'Mẫu mới', 14, 'align=right;')
line((x - 14, y + 20), (x - 6, y + 8), 'endArrow=none;strokeColor=#222222;strokeWidth=1;')

# chú giải bên phải
L = X0 + S * 8 + 40
legend = [('<b>k = 5; trọng số đồng đều</b>', 40), ('● Lớp A: 3 láng giềng', 85), ('▲ Lớp B: 2 láng giềng', 115),
          ('<b>Dự đoán: lớp A</b>', 165), ('Điểm A = 3/5 = 0,6', 210), ('Điểm B = 2/5 = 0,4', 240),
          ('Vòng tròn: mẫu được chọn', 290)]
for v, yy in legend:
    text(L, yy + 40, 230, 22, v, 14, 'align=left;')
text(60, Y0 + 58, 620, 22, '<i>Ví dụ hình học tự xây dựng; không phải kết quả trên dữ liệu cây trồng</i>', 13, 'align=center;')

xml = ('<mxfile host="drawio"><diagram id="knn" name="Hinh 2.1 - KNN k=5"><mxGraphModel dx="900" dy="600" grid="0" '
       'gridSize="10" page="1" pageWidth="760" pageHeight="560" math="0" shadow="0"><root><mxCell id="0"/>'
       '<mxCell id="1" parent="0"/>' + ''.join(cells) + '</root></mxGraphModel></diagram></mxfile>')
open(out, 'w', encoding='utf8').write(xml)
print('saved', out, len(cells), 'cells')
