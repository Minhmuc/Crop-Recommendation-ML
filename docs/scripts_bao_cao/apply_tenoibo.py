"""Áp bản sửa tên nội bộ + nhóm B + Hình 2.2 + Bảng ký hiệu 3.4.1 + bảng Phụ lục + vẽ lại Hình 3.12/3.13."""
import copy, json, re, shutil, sys
from pathlib import Path
import docx
from docx.oxml.ns import qn
from docx.shared import Cm, Emu
from PIL import Image

sys.stdout.reconfigure(encoding='utf8')
HERE = Path(__file__).parent
root = Path('D:/Crop-Recommendation-ML')
src = root / 'nhom08m.docx'
bak = root / 'backups/nhom08m_truoc_tenoibo_17.docx'
out = Path(sys.argv[1])
if not bak.exists():
    shutil.copy2(src, bak)
D = docx.Document(src)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
body = D.element.body
ptext = lambda el: ''.join(t.text or '' for t in el.iter(W + 't'))

# ---------- A. ánh xạ id giống extract.py ----------
targets = json.load(open(HERE / 'targets.json', encoding='utf8'))
pat = re.compile(open(HERE / 'extract.py', encoding='utf8').read().split("pat=re.compile(r'")[1].split("')\n")[0])
id2el, n, started = {}, 0, False
for el in body.iter(W + 'p'):
    txt = ptext(el)
    if not started:
        started = txt.strip() == 'MỞ ĐẦU'
        continue
    if txt.strip() == 'TÀI LIỆU THAM KHẢO':
        break
    if pat.search(txt):
        n += 1; id2el[n] = el
assert n == len(targets) and all(ptext(id2el[t['id']]) == t['text'] for t in targets)

# ---------- B. thay chuỗi trong đoạn (kể cả khi chuỗi trải qua nhiều run) ----------
def replace_in(el, old, new):
    ts = [t for t in el.iter(W + 't') if t.text]
    full = ''.join(t.text for t in ts)
    assert full.count(old) == 1, (old, full[:80])
    a = full.index(old); b = a + len(old); pos = 0; first = True
    for t in ts:
        s, e = pos, pos + len(t.text); pos = e
        if e <= a or s >= b:
            continue
        lo, hi = max(a, s) - s, min(b, e) - s
        if first:
            t.text = t.text[:lo] + new + t.text[hi:]; first = False
        else:
            t.text = t.text[:lo] + t.text[hi:]
        t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')

edits = json.load(open(HERE / 'edits.json', encoding='utf8'))
edits += [
    {'id': 35, 'old': 'cấu hình KNN dùng ở phần minh họa của notebook:',
     'new': 'cấu hình KNN được dùng làm điểm xuất phát của thực nghiệm:'},
    {'id': 23, 'old': 'Các bước thực nghiệm và dữ liệu dùng ở từng bước được liệt kê trong Bảng 2.6.',
     'new': 'Quy trình tổng thể được tóm tắt ở Hình 2.2; các bước thực nghiệm và dữ liệu dùng ở từng bước '
            'được liệt kê trong Bảng 2.6.'},
]
for e in edits:
    replace_in(id2el[e['id']], e['old'], e['new'])
print('edits:', len(edits))

# ---------- tiện ích ----------
bm_id = [max(int(b.get(qn('w:id'))) for b in body.iter(W + 'bookmarkStart')) + 1]
def set_caption(p_el, text, bmname):
    for tag in ('bookmarkStart', 'bookmarkEnd'):
        for b in list(p_el.iter(W + tag)):
            b.getparent().remove(b)
    ts = [t for t in p_el.iter(W + 't')]
    ts[0].text = text
    for t in ts[1:]:
        t.getparent().remove(t)
    runs = p_el.findall(W + 'r')
    s = p_el.makeelement(W + 'bookmarkStart', {qn('w:id'): str(bm_id[0]), qn('w:name'): bmname})
    e = p_el.makeelement(W + 'bookmarkEnd', {qn('w:id'): str(bm_id[0])})
    runs[0].addprevious(s); runs[-1].addnext(e); bm_id[0] += 1

def caption_el(prefix):
    c = [p for p in body.iter(W + 'p') if ptext(p).startswith(prefix)
         and p.find(W + 'pPr/' + W + 'pStyle') is not None
         and p.find(W + 'pPr/' + W + 'pStyle').get(qn('w:val')) in ('HinhAnh', 'BangBieu')]
    assert len(c) == 1, (prefix, len(c)); return c[0]

def set_cell(tc, text):
    ps = tc.findall(W + 'p')
    for p in ps[1:]:
        tc.remove(p)
    ts = list(ps[0].iter(W + 't'))
    if not ts:
        r = ps[0].makeelement(W + 'r', {}); t = r.makeelement(W + 't', {}); r.append(t); ps[0].append(r); ts = [t]
    ts[0].text = text
    for t in ts[1:]:
        t.getparent().remove(t)

def build_table(template_first_cell, header, rows):
    tpl = [t for t in body.iter(W + 'tbl') if ptext(t.find(W + 'tr')).startswith(template_first_cell)][0]
    tbl = copy.deepcopy(tpl)
    trs = tbl.findall(W + 'tr'); hdr, data = trs[0], trs[1]
    for tr in trs[1:]:
        tbl.remove(tr)
    for tc, h in zip(hdr.findall(W + 'tc'), header):
        set_cell(tc, h)
    for row in rows:
        tr = copy.deepcopy(data)
        for tc, v in zip(tr.findall(W + 'tc'), row):
            set_cell(tc, v)
        tbl.append(tr)
    return tbl

# ---------- D. câu dẫn Bảng 2.4 ----------
ins = json.load(open(HERE / 'chen_doan.json', encoding='utf8'))[0]
tmpl_para = id2el[17]                      # một đoạn văn NoiDung
newp = copy.deepcopy(tmpl_para)
for t in list(newp.iter(W + 't'))[1:]:
    t.getparent().remove(t)
list(newp.iter(W + 't'))[0].text = ins['text']
id2el[ins['insert_before_id']].addprevious(newp)

# ---------- E. Hình 2.2 ----------
from docx.text.paragraph import Paragraph
after23 = id2el[23].getnext()
img_p = Paragraph(after23, D._body).insert_paragraph_before()
img_p.alignment = 1
img_p.paragraph_format.keep_with_next = True
img_p.add_run().add_picture(str(HERE / 'quy_trinh.png'), width=Cm(15))
cap21 = caption_el('Hình 2.1:')
cap22 = copy.deepcopy(cap21)
set_caption(cap22, 'Hình 2.2: Quy trình thực nghiệm tổng thể', '_Toc900000011')
img_p._p.addnext(cap22)

# ---------- F. Bảng ký hiệu ở 3.4.1 + đánh số lại bảng chương 3 ----------
bk = json.load(open(HERE / 'bang_ky_hieu.json', encoding='utf8'))
anchor = id2el[bk['place_after_id']]
k = None
el = anchor.getnext()
while el is not None:
    m = re.match(r'Bảng 3\.(\d+):', ptext(el)) if el.tag == W + 'p' else None
    if m:
        k = int(m.group(1)); break
    el = el.getnext()
print('bảng mới = Bảng 3.%d' % k)
BANG = re.compile(r'Bảng 3\.(\d+)')
for t in D.element.body.iter(W + 't'):
    if t.text and 'Bảng 3.' in t.text:
        t.text = BANG.sub(lambda m: f'Bảng 3.{int(m.group(1)) + 1}' if int(m.group(1)) >= k else m.group(0), t.text)
for t in D.element.body.iter(W + 't'):
    if t.text and 'Bảng 3.x' in t.text:
        t.text = t.text.replace('Bảng 3.x', f'Bảng 3.{k}')
capk = copy.deepcopy(caption_el('Bảng 3.1:'))
set_caption(capk, bk['caption'].replace('Bảng 3.x', f'Bảng 3.{k}'), '_Toc900000012')
tblk = build_table('Hạn chế', bk['header'], bk['rows'])

def set_widths(tbl, cms):
    tw = [int(c / 2.54 * 1440) for c in cms]
    grid = tbl.find(W + 'tblGrid')
    for gc, w in zip(grid.findall(W + 'gridCol'), tw):
        gc.set(qn('w:w'), str(w))
    for tr in tbl.findall(W + 'tr'):
        for tc, w in zip(tr.findall(W + 'tc'), tw):
            tcw = tc.find(W + 'tcPr/' + W + 'tcW')
            if tcw is not None:
                tcw.set(qn('w:w'), str(w)); tcw.set(qn('w:type'), 'dxa')
set_widths(tblk, [3.1, 3.4, 5.1, 4.4])
anchor.addnext(capk); capk.addnext(tblk)

# ---------- G. bảng Phụ lục ----------
pl = json.load(open(HERE / 'bang_phu_luc.json', encoding='utf8'))
rows = [[c.replace(' (cấu hình revision 7)', '') for c in r] for r in pl['rows']]
assert not any('revision' in c for r in rows for c in r)
files_p = [p for p in body.iter(W + 'p') if ptext(p).startswith('Các tệp chính gồm notebook thực nghiệm')][0]
for t in list(files_p.iter(W + 't'))[1:]:
    t.getparent().remove(t)
list(files_p.iter(W + 't'))[0].text = 'Bảng PL.1 liệt kê các tệp chính trong kho mã nguồn và vai trò của từng tệp.'
cappl = copy.deepcopy(caption_el('Bảng 3.1:'))
set_caption(cappl, pl['caption'], '_Toc900000013')
tblpl = build_table('Khóa', pl['header'], rows)
files_p.addnext(cappl); cappl.addnext(tblpl)

# ---------- I. thay ảnh Hình 3.12, 3.13 ----------
def replace_image(prefix, png):
    cap = caption_el(prefix); ip = cap.getprevious()
    blip = list(ip.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}blip'))[0]
    part = D.part.related_parts[blip.get(qn('r:embed'))]
    part._blob = open(png, 'rb').read()
    w, h = Image.open(png).size
    for ext in ip.iter('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent'):
        cx = int(ext.get('cx')); ext.set('cy', str(int(cx * h / w)))
    for ext in ip.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}ext'):
        if ext.get('cx'):
            cx = int(ext.get('cx')); ext.set('cy', str(int(cx * h / w)))
replace_image('Hình 3.12:', HERE / 'hinh_3_12_bien_the_knn_B.png')
replace_image('Hình 3.13:', HERE / 'hinh_3_13_duong_cong_hoc_B.png')

# ---------- H. danh mục hình/bảng: đồng bộ chữ + thêm 2 dòng ----------
caps = {}
for p in body.iter(W + 'p'):
    s = p.find(W + 'pPr/' + W + 'pStyle')
    if s is not None and s.get(qn('w:val')) in ('HinhAnh', 'BangBieu'):
        m = re.match(r'((Hình|Bảng) \d+\.\d+):', ptext(p))
        if m:
            caps[m.group(1)] = ptext(p)
toc9 = [p for p in body.iter(W + 'p') if p.find(W + 'pPr/' + W + 'pStyle') is not None
        and p.find(W + 'pPr/' + W + 'pStyle').get(qn('w:val')) == 'TableofFigures']
if not toc9:
    toc9 = [p for p in body.iter(W + 'p') if re.match(r'(Hình|Bảng) \d+\.\d+:', ptext(p)) and 'PAGEREF' in ''.join(x.text or '' for x in p.iter(W + 'instrText'))]
def entry_text_runs(p):
    h = p.find(W + 'hyperlink')
    return [t for t in (h if h is not None else p).iter(W + 't') if t.text]
for p in toc9:
    ts = entry_text_runs(p)
    label = re.match(r'((Hình|Bảng) \d+\.\d+):', ''.join(t.text for t in ts)).group(1)
    ts[0].text = caps[label]
    for t in ts[1:-1]:
        t.text = ''
def add_entry(after_label, label, bm):
    src_p = [p for p in toc9 if ''.join(t.text for t in entry_text_runs(p)).startswith(after_label + ':')][0]
    p = copy.deepcopy(src_p)
    for h in p.iter(W + 'hyperlink'):
        h.set(qn('w:anchor'), bm)
    for it in p.iter(W + 'instrText'):
        if 'PAGEREF' in it.text:
            it.text = f' PAGEREF {bm} \\h '
    ts = entry_text_runs(p); ts[0].text = caps[label]
    src_p.addnext(p)
add_entry('Hình 2.1', 'Hình 2.2', '_Toc900000011')
add_entry(f'Bảng 3.{k - 1}', f'Bảng 3.{k}', '_Toc900000012')

D.save(out)
left = [w for w in ('KNN_final', 'start_7', 'tuned_7', 'start_5', 'tuned_5', 'revision', 'outputs/', 'ddof', 'Bảng 3.x')
        if any(w in (t.text or '') for t in body.iter(W + 't'))]
print('còn sót:', left)
print('saved', out)
