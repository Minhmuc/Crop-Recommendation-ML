"""Sửa theo QA đợt 4 (nên sửa + tùy chọn), trên bản đã căn trang."""
import json, re, sys
from pathlib import Path
import docx
from docx.oxml.ns import qn

sys.stdout.reconfigure(encoding='utf8')
HERE = Path(__file__).parent
src, out = Path(sys.argv[1]), Path(sys.argv[2])
D = docx.Document(src)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
XS = '{http://www.w3.org/XML/1998/namespace}space'
body = D.element.body
sty = lambda p: (p.find(W + 'pPr/' + W + 'pStyle').get(qn('w:val')) if p.find(W + 'pPr/' + W + 'pStyle') is not None else '')
ptext = lambda el: ''.join((t.text or '') for t in el.iter(W + 't'))
ws = lambda s: re.sub(r'\s+', ' ', s).strip()
exec(open(HERE / 'apply_dot4.py', encoding='utf8').read().split('def paras():')[0].split("log = []")[1])  # norm_map, replace_norm

def paras():
    return [p for p in body.iter(W + 'p') if 'toc' not in sty(p).lower()]
miss = []
def rep(old, new):
    o = ws(old); ps = [p for p in paras() if o in norm_map(p)[0]]
    if len(ps) != 1 or not replace_norm(ps[0], old, new):
        miss.append(old[:70])

for q in json.load(open(HERE / 'qa/sua.json', encoding='utf8')):
    rep(q['old'], q['new'])
# tùy chọn 8: "Vì vậy … được giữ lại vì …"
for p in paras():
    s = norm_map(p)[0]
    m = re.search(r'Vì vậy, (các điểm K cao[^.]*?được giữ lại vì)', s)
    if m:
        replace_norm(p, 'Vì vậy, ' + m.group(1), m.group(1)[0].upper() + m.group(1)[1:]); break
else:
    miss.append('Vì vậy, các điểm K cao…')
# tùy chọn 9: "ph thuộc" trong lời văn 2.2.3
hits = [p for p in paras() if 'ph thuộc' in norm_map(p)[0]]
for p in hits:
    replace_norm(p, 'ph thuộc', 'pH thuộc')
print('ph→pH:', len(hits))
# tùy chọn 10: câu dẫn Bảng 2.1 lên trước bảng
lead = [p for p in paras() if ptext(p).startswith('Mục tiêu và chỉ số theo dõi được nêu ở Bảng 2.1')]
cap = [p for p in body.iter(W + 'p') if ptext(p).startswith('Bảng 2.1:') and sty(p) == 'BangBieu']
if len(lead) == 1 and len(cap) == 1 and body.index(lead[0]) > body.index(cap[0]):
    cap[0].addprevious(lead[0]); print('đưa câu dẫn Bảng 2.1 lên trước bảng')
D.save(out)
print('không khớp:', miss or 'không')
