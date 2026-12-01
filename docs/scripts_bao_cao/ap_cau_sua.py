"""Áp 36 câu sửa văn phong đợt 2 (người dùng duyệt 01/12/2026)."""
import json, re, shutil, sys
from pathlib import Path
import docx
from docx.oxml.ns import qn

sys.stdout.reconfigure(encoding='utf8')
HERE = Path(__file__).parent
root = Path('D:/Crop-Recommendation-ML')
bak = root / 'backups/nhom08m_truoc_raodon_dot2_29.docx'
if not bak.exists():
    shutil.copy2(root / 'nhom08m.docx', bak)
D = docx.Document(bak)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
XS = '{http://www.w3.org/XML/1998/namespace}space'
body = D.element.body
sty = lambda p: (p.find(W + 'pPr/' + W + 'pStyle').get(qn('w:val')) if p.find(W + 'pPr/' + W + 'pStyle') is not None else '')
ws = lambda s: re.sub(r'\s+', ' ', s).strip()
src = open('C:/Users/nguye/AppData/Local/Temp/claude/8de2532993f94c08/2e61dde0-a818-4356-9ccb-2cca9776e61e/scratchpad/dot4/apply_dot4.py', encoding='utf8').read()
exec(src.split('def paras():')[0].split('log = []')[1])          # norm_map, replace_norm (đã kiểm ở đợt 4)

paras = [p for p in body.iter(W + 'p') if 'toc' not in sty(p).lower()]
C = json.load(open(HERE / 'cau_sua.json', encoding='utf8'))
miss = []
for i, c in enumerate(C):
    o = ws(c['goc']); hits = [p for p in paras if o in norm_map(p)[0]]
    if len(hits) != 1 or not replace_norm(hits[0], c['goc'], c['moi'] or ''):
        miss.append((i, c['trang'], len(hits), c['goc'][:70]))
D.save(sys.argv[1])
print('áp được', len(C) - len(miss), '/', len(C))
for m in miss:
    print('KHÔNG KHỚP', m)
