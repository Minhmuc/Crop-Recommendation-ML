"""Sửa theo soát in cuối (01/12/2026): thay Hình 3.2–3.4, giữ khối Bảng 3.7/3.18, căn ô Bảng 3.6, khoảng sau Bảng 2.4/3.13."""
import shutil, sys
from pathlib import Path
import docx
from docx.oxml.ns import qn
from docx.shared import Cm
from PIL import Image
sys.stdout.reconfigure(encoding='utf8')
root = Path('D:/Crop-Recommendation-ML')
bak = root / 'backups/nhom08m_truoc_in_cuoi_36.docx'
if not bak.exists(): shutil.copy2(root / 'nhom08m.docx', bak)
D = docx.Document(bak)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
WP = '{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}'
body = D.element.body
txt = lambda el: ''.join(x.text or '' for x in el.iter(W + 't'))
H = root / 'docs/hinh_bao_cao'
IMG = {'Hình 3.2:': (H / 'hist_npk_nhietdo_A.png', 15.5), 'Hình 3.3:': (H / 'hist_doam_ph_mua_A.png', 15.5), 'Hình 3.4:': (H / 'tuong_quan_A.png', 11.5)}
caps = {}
for p in body.iter(W + 'p'):
    t = txt(p)
    for k in list(IMG) + ['Bảng 3.6:', 'Bảng 3.7:', 'Bảng 3.18:', 'Bảng 2.4:', 'Bảng 3.13:']:
        nx = p.getnext(); pv = p.getprevious()
        if t.startswith(k) and ((nx is not None and nx.tag == W + 'tbl') or (pv is not None and list(pv.iter(A + 'blip')))):
            caps[k] = p
done = []
for k, (f, wcm) in IMG.items():
    ip = caps[k].getprevious()
    blip = list(ip.iter(A + 'blip'))[0]
    D.part.related_parts[blip.get(qn('r:embed'))]._blob = open(f, 'rb').read()
    w, h = Image.open(f).size
    for e in list(ip.iter(WP + 'extent')) + list(ip.iter(A + 'ext')):
        if e.get('cx'):
            e.set('cx', str(int(Cm(wcm)))); e.set('cy', str(int(Cm(wcm) * h / w)))
    done.append(k)
def keep_table(tbl):
    trs = tbl.findall(W + 'tr')
    for i, tr in enumerate(trs):
        trPr = tr.find(W + 'trPr')
        if trPr is None:
            trPr = tr.makeelement(W + 'trPr', {}); tr.insert(0, trPr)
        if trPr.find(W + 'cantSplit') is None: trPr.append(trPr.makeelement(W + 'cantSplit', {}))
        if i < len(trs) - 1:
            for p in tr.iter(W + 'p'):
                pPr = p.find(W + 'pPr')
                if pPr is None:
                    pPr = p.makeelement(W + 'pPr', {}); p.insert(0, pPr)
                if pPr.find(W + 'keepNext') is None:
                    ps = pPr.find(W + 'pStyle'); pPr.insert(1 if ps is not None and pPr.index(ps) == 0 else 0, pPr.makeelement(W + 'keepNext', {}))
for k in ('Bảng 3.7:', 'Bảng 3.18:'):
    keep_table(caps[k].getnext()); done.append(k + ' giữ khối')
for tr in caps['Bảng 3.6:'].getnext().findall(W + 'tr'):
    for tc in tr.findall(W + 'tc'):
        tcPr = tc.find(W + 'tcPr')
        if tcPr is None:
            tcPr = tc.makeelement(W + 'tcPr', {}); tc.insert(0, tcPr)
        for x in tcPr.findall(W + 'vAlign'): tcPr.remove(x)
        tcPr.append(tcPr.makeelement(W + 'vAlign', {qn('w:val'): 'center'}))
done.append('Bảng 3.6 căn giữa dọc')
for k in ('Bảng 2.4:', 'Bảng 3.13:'):
    after = caps[k].getnext().getnext()
    pPr = after.find(W + 'pPr')
    if pPr is None:
        pPr = after.makeelement(W + 'pPr', {}); after.insert(0, pPr)
    sp = pPr.find(W + 'spacing')
    if sp is None:
        sp = pPr.makeelement(W + 'spacing', {})
        nxt = next((x for x in pPr if x.tag in (W + 'ind', W + 'contextualSpacing', W + 'jc', W + 'outlineLvl', W + 'rPr', W + 'sectPr')), None)
        (nxt.addprevious(sp) if nxt is not None else pPr.append(sp))
    sp.set(qn('w:before'), '120'); done.append(k + ' khoảng sau')
D.save(sys.argv[1]); print(done)
