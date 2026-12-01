"""Bảng 2.3: N, P, K ghi 'Số nguyên' (dữ liệu là số nguyên ở cả A và B); nới bảng bằng bề rộng các bảng khác."""
import shutil, sys
from pathlib import Path
import docx
from docx.oxml.ns import qn
sys.stdout.reconfigure(encoding='utf8')
root = Path('D:/Crop-Recommendation-ML')
bak = root / 'backups/nhom08m_truoc_bang23_37.docx'
if not bak.exists(): shutil.copy2(root / 'nhom08m.docx', bak)
D = docx.Document(bak)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
txt = lambda el: ''.join(x.text or '' for x in el.iter(W + 't'))
body = D.element.body
cap = [p for p in body.iter(W + 'p') if txt(p).startswith('Bảng 2.3:') and p.getnext() is not None and p.getnext().tag == W + 'tbl'][0]
tb = cap.getnext()
ref = [p for p in body.iter(W + 'p') if txt(p).startswith('Bảng 2.1:') and p.getnext() is not None and p.getnext().tag == W + 'tbl'][0].getnext()
total = sum(int(g.get(qn('w:w'))) for g in ref.find(W + 'tblGrid'))
n = 0
for tr in tb.findall(W + 'tr')[1:]:
    tcs = tr.findall(W + 'tc')
    if txt(tcs[0]) in ('N', 'P', 'K'):
        ts = list(tcs[2].iter(W + 't')); ts[0].text = 'Số nguyên'
        for t in ts[1:]: t.text = ''
        n += 1
ws = [int(total * r) for r in (0.22, 0.55, 0.23)]
for g, w in zip(tb.find(W + 'tblGrid'), ws): g.set(qn('w:w'), str(w))
for tr in tb.findall(W + 'tr'):
    for tc, w in zip(tr.findall(W + 'tc'), ws):
        tcw = tc.find(W + 'tcPr/' + W + 'tcW')
        if tcw is not None: tcw.set(qn('w:w'), str(w)); tcw.set(qn('w:type'), 'dxa')
tblW = tb.find(W + 'tblPr/' + W + 'tblW')
if tblW is not None: tblW.set(qn('w:w'), str(sum(ws))); tblW.set(qn('w:type'), 'dxa')
D.save(sys.argv[1]); print('sửa', n, 'ô; rộng', round(total / 567, 1), 'cm')
