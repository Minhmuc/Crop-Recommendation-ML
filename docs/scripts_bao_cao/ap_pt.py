import json, re, shutil, sys
from pathlib import Path
import docx
from docx.oxml.ns import qn
sys.stdout.reconfigure(encoding='utf8')
HERE = Path(__file__).parent; root = Path('D:/Crop-Recommendation-ML')
sys.path.insert(0, str(HERE))
import bang_pt, hinh_pt
bak = root / 'backups/nhom08m_truoc_phan_tram_32.docx'
if not bak.exists(): shutil.copy2(root / 'nhom08m.docx', bak)
D = docx.Document(bak)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'; XS = '{http://www.w3.org/XML/1998/namespace}space'
body = D.element.body
print(bang_pt.run(D))
for t in body.iter(W + 't'):
    if t.text and '(trung bình ± SD) (%)' in t.text:
        t.text = t.text.replace('(trung bình ± SD) (%)', '(%, trung bình ± SD)')
print(hinh_pt.run(D))
import copy
cap36 = [p for p in body.iter(W + 'p') if ''.join(x.text or '' for x in p.iter(W + 't')).startswith('Bảng 3.6:') and p.getnext() is not None and p.getnext().tag == W + 'tbl'][0]
for tr in cap36.getnext().findall(W + 'tr')[1:]:
    tcs = tr.findall(W + 'tc'); src, dst = tcs[3], tcs[2]
    for tag in ('tcPr',):
        a, b = src.find(W + tag), dst.find(W + tag)
        va = a.find(W + 'vAlign') if a is not None else None
        if va is not None and b is not None:
            for x in b.findall(W + 'vAlign'): b.remove(x)
            b.append(copy.deepcopy(va))
    sp, dp = src.find(W + 'p'), dst.find(W + 'p')
    spp, dpp = sp.find(W + 'pPr'), dp.find(W + 'pPr')
    if spp is not None:
        if dpp is not None: dp.remove(dpp)
        dp.insert(0, copy.deepcopy(spp))
sty = lambda p: (p.find(W + 'pPr/' + W + 'pStyle').get(qn('w:val')) if p.find(W + 'pPr/' + W + 'pStyle') is not None else '')
ws = lambda s: re.sub(r'\s+', ' ', s).strip()
src = open(HERE.parent / 'dot4/apply_dot4.py', encoding='utf8').read()
exec(src.split('def paras():')[0].split('log = []')[1])
paras = [p for p in body.iter(W + 'p') if 'toc' not in sty(p).lower()]
miss = []
for i, c in enumerate(json.load(open(HERE / 'sua_loi_van.json', encoding='utf8'))):
    o = ws(c['goc']); hits = [p for p in paras if o in norm_map(p)[0]]
    if len(hits) != 1 or not replace_norm(hits[0], c['goc'], c['moi']):
        miss.append((i, len(hits), c['goc'][:70]))
D.save(sys.argv[1]); print('lời văn không khớp:', miss)
