"""Đợt 4: cắt nội dung thừa (người dùng duyệt 30/11, giữ Hình 1.1–1.2).
Thao tác câu chữ từ ops.json (người viết Opus) + xóa Bảng 2.6, Hình 3.1, 3.5, 3.11, 3.12, Bảng 3.19, mục 3.1.2;
đánh số lại hình/bảng/mục, cập nhật mục lục và danh mục."""
import copy, json, re, shutil, sys
from pathlib import Path
import docx
from docx.oxml.ns import qn

sys.stdout.reconfigure(encoding='utf8')
HERE = Path(__file__).parent
root = Path('D:/Crop-Recommendation-ML')
bak = root / 'backups/nhom08m_truoc_dot4_23.docx'
if not bak.exists():
    shutil.copy2(root / 'nhom08m.docx', bak)
out = Path(sys.argv[1])
D = docx.Document(bak)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
XS = '{http://www.w3.org/XML/1998/namespace}space'
body = D.element.body
sty = lambda p: (p.find(W + 'pPr/' + W + 'pStyle').get(qn('w:val')) if p.find(W + 'pPr/' + W + 'pStyle') is not None else '')
ptext = lambda el: ''.join((t.text or '') if t.tag == W + 't' else '-' for t in el.iter(W + 't', W + 'noBreakHyphen'))
ws = lambda s: re.sub(r'\s+', ' ', s).strip()
log = []

def norm_map(p):
    chars = []
    for tk in [x for x in p.iter(W + 't', W + 'noBreakHyphen') if x.tag != W + 't' or x.text]:
        s = '-' if tk.tag == W + 'noBreakHyphen' else tk.text
        for i, ch in enumerate(s):
            chars.append((ch, tk, i))
    out_, idx = [], []
    for k, (ch, tk, i) in enumerate(chars):
        if ch.isspace():
            if out_ and out_[-1] == ' ':
                continue
            ch = ' '
        out_.append(ch); idx.append(k)
    return ''.join(out_), idx, chars

def replace_norm(p, old, new):
    s, idx, chars = norm_map(p)
    old = ws(old); a = s.find(old)
    if a < 0 or s.find(old, a + 1) >= 0:
        return False
    b = a + len(old)
    if not new:
        if b < len(s) and s[b] == ' ':
            b += 1
        elif a > 0 and s[a - 1] == ' ':
            a -= 1
    ks = range(idx[a], idx[b - 1] + 1)
    by_tok = {}
    for k in ks:
        ch, tk, i = chars[k]; by_tok.setdefault(id(tk), [tk, []])[1].append(i)
    first_t = next((chars[k][1] for k in ks if chars[k][1].tag == W + 't'), None)
    done = False
    for _, (tk, offs) in by_tok.items():
        if tk.tag == W + 'noBreakHyphen':
            tk.getparent().remove(tk); continue
        lo, hi = min(offs), max(offs) + 1
        tk.text = (tk.text[:lo] + new + tk.text[hi:]) if (tk is first_t and not done) else (tk.text[:lo] + tk.text[hi:])
        if tk is first_t:
            done = True
        tk.set(XS, 'preserve')
    return done or not new

def paras():
    return [p for p in body.iter(W + 'p') if 'toc' not in sty(p).lower()]

def apply_replace(old, new, tag):
    o = ws(old); ps = [p for p in paras() if o in norm_map(p)[0]]
    if len(ps) != 1:
        log.append(f'KHÔNG KHỚP ({len(ps)}) [{tag}]: {old[:80]}'); return
    if not replace_norm(ps[0], old, new):
        log.append(f'LỖI THAY [{tag}]: {old[:80]}')

def find_start(start, tag):
    s = ws(start); ps = [p for p in paras() if norm_map(p)[0].startswith(s)]
    if len(ps) != 1:
        log.append(f'KHÔNG KHỚP ĐẦU ĐOẠN ({len(ps)}) [{tag}]: {start[:80]}'); return None
    return ps[0]

def caption_el(prefix):
    c = [p for p in body.iter(W + 'p') if ptext(p).startswith(prefix) and sty(p) in ('HinhAnh', 'BangBieu')]
    if not c and not prefix.startswith(('Hình', 'Bảng')):        # bảng không đánh số (danh mục từ viết tắt)
        c = [p for p in body.iter(W + 'p') if ptext(p).strip() == prefix.strip() and sty(p).startswith('Heading')]
    assert len(c) == 1, (prefix, len(c)); return c[0]

def table_after(cap):
    el = cap.getnext()
    while el is not None and el.tag != W + 'tbl':
        el = el.getnext()
    return el

def set_cell(tc, text):
    ps = tc.findall(W + 'p')
    for p in ps[1:]:
        tc.remove(p)
    p = ps[0]
    for x in list(p.iter(W + 'noBreakHyphen')):
        x.getparent().remove(x)
    ts = list(p.iter(W + 't'))
    if not ts:
        r = p.makeelement(W + 'r', {}); t = r.makeelement(W + 't', {}); r.append(t); p.append(r); ts = [t]
    ts[0].text = text; ts[0].set(XS, 'preserve')
    for t in ts[1:]:
        t.getparent().remove(t)

# ---------------- 1. thao tác câu chữ & bảng của người viết ----------------
OPS = json.load(open(HERE / 'ops.json', encoding='utf8'))
for k, op in enumerate(OPS):
    o, tag = op['op'], f"{op.get('ma', '')}#{k}"
    try:
        if o == 'replace':
            apply_replace(op['old'], op['new'], tag)
        elif o == 'delete_para':
            p = find_start(op['startswith'], tag)
            if p is not None:
                p.getparent().remove(p)
        elif o == 'insert_para_after':
            a = find_start(op['anchor'], tag)
            if a is not None:
                n = copy.deepcopy(a)
                for x in list(n.iter(W + 'noBreakHyphen')) + list(n.iter(W + 'bookmarkStart')) + list(n.iter(W + 'bookmarkEnd')):
                    x.getparent().remove(x)
                ts = list(n.iter(W + 't')); ts[0].text = op['text']; ts[0].set(XS, 'preserve')
                for t in ts[1:]:
                    t.getparent().remove(t)
                a.addnext(n)
        elif o == 'table_set':
            tbl = table_after(caption_el(op['caption_startswith']))
            trs = tbl.findall(W + 'tr')
            if op.get('header'):
                hdr = trs[0]; tcs = hdr.findall(W + 'tc')
                while len(tcs) > len(op['header']):              # bỏ cột thừa ở mọi dòng (cột cuối)
                    for tr in tbl.findall(W + 'tr'):
                        tr.remove(tr.findall(W + 'tc')[-1])
                    g = tbl.find(W + 'tblGrid'); g.remove(g.findall(W + 'gridCol')[-1]); tcs = hdr.findall(W + 'tc')
                for tc, h in zip(tcs, op['header']):
                    set_cell(tc, h)
            trs = tbl.findall(W + 'tr'); data_tpl = trs[1]
            for tr in trs[1:]:
                tbl.remove(tr)
            for row in op['rows']:
                tr = copy.deepcopy(data_tpl)
                for tc, v in zip(tr.findall(W + 'tc'), row):
                    set_cell(tc, v)
                tbl.append(tr)
        elif o == 'table_delete_rows':
            tbl = table_after(caption_el(op['caption_startswith']))
            for fc in op['first_cells']:
                hit = [tr for tr in tbl.findall(W + 'tr') if ws(ptext(tr.findall(W + 'tc')[0])) == ws(fc)]
                if len(hit) != 1:
                    log.append(f'KHÔNG THẤY DÒNG [{tag}]: {fc}'); continue
                tbl.remove(hit[0])
        elif o == 'table_delete_col':
            tbl = table_after(caption_el(op['caption_startswith']))
            hdr = [ws(ptext(tc)) for tc in tbl.findall(W + 'tr')[0].findall(W + 'tc')]
            j = [i for i, h in enumerate(hdr) if ws(op['header']) in h]
            if len(j) != 1:
                log.append(f'KHÔNG THẤY CỘT [{tag}]: {op["header"]} trong {hdr}'); continue
            j = j[0]
            for tr in tbl.findall(W + 'tr'):
                tr.remove(tr.findall(W + 'tc')[j])
            g = tbl.find(W + 'tblGrid'); g.remove(g.findall(W + 'gridCol')[j])
        else:
            log.append(f'OP LẠ [{tag}]: {o}')
    except AssertionError as e:
        log.append(f'LỖI [{tag}]: {e}')

# ---------------- 2. xóa hình/bảng/mục ----------------
def toc_entry(prefix):
    return [p for p in body.iter(W + 'p') if 'toc' in sty(p).lower() and ptext(p).startswith(prefix)]
for lab in ('Hình 3.1:', 'Hình 3.5:', 'Hình 3.11:', 'Hình 3.12:'):
    cap = caption_el(lab); img = cap.getprevious()
    assert list(img.iter(W + 'drawing')), lab
    img.getparent().remove(img); cap.getparent().remove(cap)
    for e in toc_entry(lab):
        e.getparent().remove(e)
for lab in ('Bảng 2.6:', 'Bảng 3.19:'):
    cap = caption_el(lab); tbl = table_after(cap)
    tbl.getparent().remove(tbl); cap.getparent().remove(cap)
    for e in toc_entry(lab):
        e.getparent().remove(e)
h = [p for p in paras() if ptext(p).startswith('3.1.2. Quy ước trình bày kết quả')]
assert len(h) == 1
el = h[0].getnext(); h[0].getparent().remove(h[0])
while el is not None and not sty(el).startswith('Heading'):
    nxt = el.getnext(); el.getparent().remove(el); el = nxt
for e in toc_entry('3.1.2. Quy ước'):
    e.getparent().remove(e)

# ---------------- 3. đánh số lại hình, bảng, mục ----------------
order = {'Hình': [], 'Bảng': []}
for p in body.iter(W + 'p'):
    if sty(p) in ('HinhAnh', 'BangBieu'):
        m = re.match(r'(Hình|Bảng) (\d+)\.(\d+):', ptext(p))
        if m:
            order[m.group(1)].append((int(m.group(2)), int(m.group(3))))
mapping = {}
for kind, labs in order.items():
    cnt = {}
    for ch, n in labs:
        cnt[ch] = cnt.get(ch, 0) + 1
        mapping[(kind, ch, n)] = cnt[ch]
deleted = {('Hình', 3, 1), ('Hình', 3, 5), ('Hình', 3, 11), ('Hình', 3, 12), ('Bảng', 2, 6), ('Bảng', 3, 19)}
REF = re.compile(r'(Hình|Bảng) (\d+)\.(\d+)')
dangling = set()
def sub(m):
    key = (m.group(1), int(m.group(2)), int(m.group(3)))
    if key in deleted:
        dangling.add(m.group(0))
    if key in mapping:
        return f'{m.group(1)} {key[1]}.{mapping[key]}'
    return m.group(0)
for t in body.iter(W + 't'):
    if t.text and REF.search(t.text):
        t.text = REF.sub(sub, t.text)
for t in body.iter(W + 't'):
    if t.text and '3.1.3' in t.text:
        t.text = t.text.replace('3.1.3.', '3.1.2.').replace('mục 3.1.3', 'mục 3.1.2')

D.save(out)
print('thao tác:', len(OPS))
print('dẫn chiếu tới phần đã xóa còn sót:', dangling or 'không')
print('\n'.join(log) if log else 'mọi thao tác khớp')
print('saved', out)
