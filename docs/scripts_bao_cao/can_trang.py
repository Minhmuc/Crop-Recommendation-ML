"""Căn trang sau đợt 4: tên hình không 'giữ với đoạn sau'; rút 3.6 để không tràn 2 dòng sang trang mới;
thu nhỏ hình bị đẩy (tham số dòng lệnh)."""
import sys, json
from pathlib import Path
import docx
from docx.oxml.ns import qn

sys.stdout.reconfigure(encoding='utf8')
src, out = Path(sys.argv[1]), Path(sys.argv[2])
shrink = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}      # {"Hình 3.8:": 0.85}
D = docx.Document(src)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
body = D.element.body
sty = lambda p: (p.find(W + 'pPr/' + W + 'pStyle').get(qn('w:val')) if p.find(W + 'pPr/' + W + 'pStyle') is not None else '')
ptext = lambda el: ''.join((t.text or '') for t in el.iter(W + 't'))

# 1. tên hình (dưới hình) không cần giữ với đoạn sau
n = 0
for p in body.iter(W + 'p'):
    if sty(p) == 'HinhAnh':
        for kn in list(p.iter(W + 'keepNext')):
            kn.getparent().remove(kn); n += 1
st = D.styles['HinhAnh']._element.find(W + 'pPr')
if st is not None:
    for kn in list(st.iter(W + 'keepNext')):
        kn.getparent().remove(kn); n += 1
print('bỏ keepNext ở tên hình:', n)

# 2. 3.6: bỏ câu dẫn thừa, gọn câu đầu
for p in D.paragraphs:
    if p.text.startswith('Chương 3 đã trình bày thực nghiệm riêng trên bộ A và bộ B'):
        t = p.text
        t = t.replace('Chương 3 đã trình bày thực nghiệm riêng trên bộ A và bộ B, gồm khảo sát dữ liệu, kết quả kiểm định chéo và trên tập test của bốn mô hình, phân tích lỗi, tối ưu KNN và chương trình minh họa.',
                      'Chương 3 đã trình bày thực nghiệm trên bộ A và bộ B: khảo sát dữ liệu, kết quả của bốn mô hình, phân tích lỗi, tối ưu KNN và chương trình minh họa.')
        t = t.replace(' Phần Kết luận tổng hợp số liệu chính cùng hướng phát triển.', '')
        assert t != p.text
        for r in p.runs[1:]:
            r._r.getparent().remove(r._r)
        p.runs[0].text = t
        print('đã rút 3.6')

# 3. thu nhỏ hình được chỉ định
for prefix, f in shrink.items():
    cap = [p for p in body.iter(W + 'p') if ptext(p).startswith(prefix) and sty(p) == 'HinhAnh'][0]
    ip = cap.getprevious()
    for tag in ('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent',
                '{http://schemas.openxmlformats.org/drawingml/2006/main}ext'):
        for e in ip.iter(tag):
            if e.get('cx'):
                e.set('cx', str(int(int(e.get('cx')) * f))); e.set('cy', str(int(int(e.get('cy')) * f)))
    print('thu nhỏ', prefix, f)
# 4. cho phép bảng dài sang trang (lặp dòng tiêu đề), gỡ keepNext của đoạn dẫn kéo cả khối đi
cfg = json.loads(sys.argv[4]) if len(sys.argv) > 4 else {}
for prefix in cfg.get('table_split', []):
    cap = [p for p in body.iter(W + 'p') if ptext(p).startswith(prefix) and sty(p) == 'BangBieu'][0]
    tbl = cap.getnext()
    while tbl.tag != W + 'tbl':
        tbl = tbl.getnext()
    trs = tbl.findall(W + 'tr')
    for tr in trs[1:]:
        for kn in list(tr.iter(W + 'keepNext')):
            kn.getparent().remove(kn)
        for cs in list(tr.iter(W + 'cantSplit')):
            cs.getparent().remove(cs)
    trPr = trs[0].find(W + 'trPr')
    if trPr is None:
        trPr = trs[0].makeelement(W + 'trPr', {}); trs[0].insert(0, trPr)
    if trPr.find(W + 'tblHeader') is None:
        trPr.append(trPr.makeelement(W + 'tblHeader', {}))
    print('cho sang trang:', prefix)
for start in cfg.get('para_nokeep', []):
    ps = [p for p in body.iter(W + 'p') if ptext(p).startswith(start)]
    assert len(ps) == 1, start
    for kn in list(ps[0].iter(W + 'keepNext')):
        kn.getparent().remove(kn)
    print('gỡ giữ-với-sau:', start[:40])
# 5. đưa đoạn mô tả ngay sau tên hình lên trước hình (lấp chỗ trống, hình sang trang sau)
for prefix in cfg.get('text_before_fig', []):
    cap = [p for p in body.iter(W + 'p') if ptext(p).startswith(prefix) and sty(p) == 'HinhAnh'][0]
    img = cap.getprevious(); para = cap.getnext()
    assert list(img.iter(W + 'drawing')) and sty(para) not in ('HinhAnh', 'BangBieu') and not sty(para).startswith('Heading')
    img.addprevious(para)
    print('đưa đoạn lên trước', prefix, '|', ptext(para)[:50])
D.save(out)
