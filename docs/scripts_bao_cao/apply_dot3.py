"""Đợt 3: 71 câu văn phong + bổ sung (Bảng 2.4 hai nhóm, McNemar/η², cấu hình được chọn,
đối chiếu nghiên cứu Bảng 3.8 + TLTK Mancer, Hình 3.17 kiến trúc ứng dụng)."""
import copy, json, re, shutil, sys
from pathlib import Path
import docx
from docx.oxml.ns import qn
from docx.shared import Cm
from docx.text.paragraph import Paragraph
from docx.opc.constants import RELATIONSHIP_TYPE
from PIL import Image

sys.stdout.reconfigure(encoding='utf8')
HERE = Path(__file__).parent
root = Path('D:/Crop-Recommendation-ML')
bak = root / 'backups/nhom08m_truoc_dot3_22.docx'
if not bak.exists():
    shutil.copy2(root / 'nhom08m.docx', bak)
out = Path(sys.argv[1])
D = docx.Document(bak)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
XS = '{http://www.w3.org/XML/1998/namespace}space'
body = D.element.body
sty = lambda p: (p.find(W + 'pPr/' + W + 'pStyle').get(qn('w:val')) if p.find(W + 'pPr/' + W + 'pStyle') is not None else '')
ptext = lambda el: ''.join((t.text or '') if t.tag == W + 't' else '-' for t in el.iter(W + 't', W + 'noBreakHyphen'))
log = []

# ---------------- bộ máy thay chuỗi (chuẩn hóa khoảng trắng, hiểu noBreakHyphen) ----------------
def tokens(p):
    return [x for x in p.iter(W + 't', W + 'noBreakHyphen') if x.tag != W + 't' or x.text]

def norm_map(p):
    chars = []                                   # (char, token, offset)
    for tk in tokens(p):
        s = '-' if tk.tag == W + 'noBreakHyphen' else tk.text
        for i, ch in enumerate(s):
            chars.append((ch, tk, i))
    out, idx = [], []
    for k, (ch, tk, i) in enumerate(chars):
        if ch.isspace():
            if out and out[-1] == ' ':
                continue
            ch = ' '
        out.append(ch); idx.append(k)
    return ''.join(out), idx, chars

def ws(s):
    return re.sub(r'\s+', ' ', s).strip()

def replace_norm(p, old, new):
    s, idx, chars = norm_map(p)
    old = ws(old); a = s.find(old)
    if a < 0 or s.find(old, a + 1) >= 0:
        return False
    b = a + len(old)
    if not new:                                  # xóa câu: bỏ thêm một khoảng trắng kề
        if b < len(s) and s[b] == ' ':
            b += 1
        elif a > 0 and s[a - 1] == ' ':
            a -= 1
    ks = range(idx[a], idx[b - 1] + 1)
    by_tok = {}
    for k in ks:
        ch, tk, i = chars[k]
        by_tok.setdefault(id(tk), [tk, []])[1].append(i)
    first_t = next((chars[k][1] for k in ks if chars[k][1].tag == W + 't'), None)
    inserted = False
    for _, (tk, offs) in by_tok.items():
        if tk.tag == W + 'noBreakHyphen':
            tk.getparent().remove(tk); continue
        lo, hi = min(offs), max(offs) + 1
        if tk is first_t and not inserted:
            tk.text = tk.text[:lo] + new + tk.text[hi:]; inserted = True
        else:
            tk.text = tk.text[:lo] + tk.text[hi:]
        tk.set(XS, 'preserve')
    if not inserted and new:                     # vùng chỉ toàn gạch nối: chèn vào t kế trước
        return False
    return True

def find_paras(old, scope=None):
    old = ws(old)
    res = []
    for p in (scope if scope is not None else body.iter(W + 'p')):
        if 'toc' in sty(p).lower():
            continue
        if old in norm_map(p)[0]:
            res.append(p)
    return res

def apply_replace(old, new, tag):
    ps = find_paras(old)
    if len(ps) != 1:
        log.append(f'KHÔNG KHỚP ({len(ps)}) [{tag}]: {old[:90]}'); return False
    ok = replace_norm(ps[0], old, new)
    if not ok:
        log.append(f'LỖI THAY [{tag}]: {old[:90]}')
    return ok

# ---------------- 1. 71 câu văn phong ----------------
C = json.load(open(HERE / 'ra_soat_thua/agentB/cau_sua.json', encoding='utf8'))
fix_moi = {
    59: 'Khi cấu hình đã được tối ưu, bỏ đặc trưng làm F1 macro giảm 0,58 điểm phần trăm trên A và 0,22 điểm phần trăm trên B.',
    65: 'Random Forest có điểm cao hơn KNN, nhưng khác biệt trên tập test A chưa có ý nghĩa ở mức 0,05 (p ≈ 0,065).',
}
n_ok = 0
for i, c in enumerate(C):
    moi = fix_moi.get(i, c['moi'] or '')
    if moi.startswith('(bỏ'):
        moi = ''
    n_ok += apply_replace(c['goc'], moi, f'câu {i} tr.{c["trang"]}')
print('câu văn phong áp được:', n_ok, '/', len(C))

# ---------------- 2. đánh số lại bảng chương 3 từ 3.8 (chừa chỗ Bảng 3.8 mới) ----------------
BANG = re.compile(r'Bảng 3\.(\d+)')
for t in body.iter(W + 't'):
    if t.text and 'Bảng 3.' in t.text:
        t.text = BANG.sub(lambda m: f'Bảng 3.{int(m.group(1)) + 1}' if int(m.group(1)) >= 8 else m.group(0), t.text)

S = json.load(open(HERE / 'writer/soan.json', encoding='utf8'))
bm = [max(int(b.get(qn('w:id'))) for b in body.iter(W + 'bookmarkStart')) + 1]

def para_like(tpl, text):
    p = copy.deepcopy(tpl)
    for b in list(p.iter(W + 'bookmarkStart')) + list(p.iter(W + 'bookmarkEnd')):
        b.getparent().remove(b)
    for x in list(p.iter(W + 'noBreakHyphen')):
        x.getparent().remove(x)
    for x in list(p.iter(W + 'drawing')):
        x.getparent().remove(x)
    ts = list(p.iter(W + 't'))
    ts[0].text = text; ts[0].set(XS, 'preserve')
    for t in ts[1:]:
        t.getparent().remove(t)
    return p

def caption_like(tpl, text, bmname):
    p = para_like(tpl, text)
    runs = p.findall(W + 'r')
    s = p.makeelement(W + 'bookmarkStart', {qn('w:id'): str(bm[0]), qn('w:name'): bmname})
    e = p.makeelement(W + 'bookmarkEnd', {qn('w:id'): str(bm[0])}); bm[0] += 1
    runs[0].addprevious(s); runs[-1].addnext(e)
    return p

def caption_el(prefix):
    c = [p for p in body.iter(W + 'p') if ptext(p).startswith(prefix) and sty(p) in ('HinhAnh', 'BangBieu')]
    assert len(c) == 1, (prefix, len(c)); return c[0]

def anchor_para(anchor):
    a = ws(anchor)
    c = [p for p in body.iter(W + 'p') if 'toc' not in sty(p).lower() and norm_map(p)[0].startswith(a)]
    assert len(c) == 1, (anchor, len(c)); return c[0]

def set_cell(tc, text, bold=None):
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
    if bold is not None:
        for r in p.findall(W + 'r'):
            rpr = r.find(W + 'rPr')
            if rpr is None:
                rpr = r.makeelement(W + 'rPr', {}); r.insert(0, rpr)
            for b in rpr.findall(W + 'b'):
                rpr.remove(b)
            if bold:
                rpr.insert(0, rpr.makeelement(W + 'b', {}))

def fill_table(tbl, header, rows, group_rows=()):
    trs = tbl.findall(W + 'tr'); hdr, data = trs[0], trs[1]
    for tr in trs[1:]:
        tbl.remove(tr)
    for tc, h in zip(hdr.findall(W + 'tc'), header):
        set_cell(tc, h)
    ncol = len(header)
    for i, row in enumerate(rows):
        tr = copy.deepcopy(data); tcs = tr.findall(W + 'tc')
        if i in group_rows:                         # dòng tiêu đề nhóm: gộp ô, in đậm
            for tc in tcs[1:]:
                tr.remove(tc)
            tcPr = tcs[0].find(W + 'tcPr')
            if tcPr is None:
                tcPr = tcs[0].makeelement(W + 'tcPr', {}); tcs[0].insert(0, tcPr)
            gs = tcPr.makeelement(W + 'gridSpan', {qn('w:val'): str(ncol)}); tcPr.append(gs)
            set_cell(tcs[0], row[0], bold=True)
        else:
            for tc, v in zip(tcs, row):
                set_cell(tc, v, bold=False)
        tbl.append(tr)

def set_widths(tbl, cms):
    tw = [int(c / 2.54 * 1440) for c in cms]
    grid = tbl.find(W + 'tblGrid')
    for gc, w in zip(grid.findall(W + 'gridCol'), tw):
        gc.set(qn('w:w'), str(w))
    for tr in tbl.findall(W + 'tr'):
        tcs = tr.findall(W + 'tc')
        if len(tcs) == len(cms):
            for tc, w in zip(tcs, tw):
                tcw = tc.find(W + 'tcPr/' + W + 'tcW')
                if tcw is not None:
                    tcw.set(qn('w:w'), str(w)); tcw.set(qn('w:type'), 'dxa')

def table_after(cap):
    el = cap.getnext()
    while el is not None and el.tag != W + 'tbl':
        el = el.getnext()
    return el

# ---------------- 3. thao tác của người viết ----------------
for k, op in enumerate(S):
    o = op['op']
    if o == 'replace':
        apply_replace(op['old'], op['new'], f'soạn {k}')
    elif o == 'replace_table':
        cap = caption_el(op['caption_startswith'])
        replace_norm(cap, norm_map(cap)[0], op['caption'])
        tbl = table_after(cap)
        fill_table(tbl, op['header'], op['rows'], op.get('group_rows', []))
    elif o == 'insert_para_after':
        a = anchor_para(op['anchor'])
        a.addnext(para_like(a, op['text']))
    elif o == 'add_column':
        tbl = table_after(caption_el(op['caption_startswith']))
        vals = [op['header']] + op['values']
        trs = tbl.findall(W + 'tr'); assert len(trs) == len(vals), (len(trs), len(vals))
        grid = tbl.find(W + 'tblGrid'); grid.append(copy.deepcopy(grid.findall(W + 'gridCol')[-1]))
        for tr, v in zip(trs, vals):
            tc = copy.deepcopy(tr.findall(W + 'tc')[-1]); tr.append(tc); set_cell(tc, v)
        set_widths(tbl, [0.9, 2.7, 3.1, 3.1, 1.7, 4.5])
    elif o == 'insert_table_after':
        a = anchor_para(op['anchor'])
        cap = caption_like(caption_el('Bảng 3.7:'), op['caption'], '_Toc900000021')
        tpl = [t for t in body.iter(W + 'tbl') if len(t.find(W + 'tr').findall(W + 'tc')) == 6][0]
        tbl = copy.deepcopy(tpl); fill_table(tbl, op['header'], op['rows'])
        set_widths(tbl, [3.6, 3.6, 2.1, 2.3, 2.2, 2.2])
        for p in tbl.findall(W + 'tr')[-1].iter(W + 'p'):       # không dính bảng với tiêu đề 3.3.3 + Hình 3.8
            for kn in p.iter(W + 'keepNext'):
                kn.getparent().remove(kn)
        a.addnext(cap); cap.addnext(tbl)
    elif o == 'tltk':
        mancer_text = op['text']
    elif o == 'figure_after':
        a = anchor_para(op['anchor'])
        lead = para_like(a, op['lead']); a.addnext(lead)
        img = Paragraph(lead, D._body).insert_paragraph_before()      # tạm, chuyển ra sau lead
        lead.addnext(img._p)
        img.alignment = 1; img.paragraph_format.keep_with_next = True
        img.add_run().add_picture(str(root / 'docs/hinh_bao_cao/kien_truc_ung_dung_drawio.png'), width=Cm(15.5))
        cap = caption_like(caption_el('Hình 3.16:'), op['caption'], '_Toc900000022')
        img._p.addnext(cap)

# ---------------- 4. TLTK: thêm Mancer [M], đánh số lại theo thứ tự trích ----------------
tl_head = [p for p in body.iter(W + 'p') if ptext(p).strip() == 'TÀI LIỆU THAM KHẢO' and sty(p) == 'Heading1'][0]
CIT = re.compile(r'\[(\d+|M)\]')
order = []
for el in body:
    if el is tl_head:
        break
    for t in el.iter(W + 't'):
        for m in CIT.finditer(t.text or ''):
            if m.group(1) not in order:
                order.append(m.group(1))
newnum = {k: i + 1 for i, k in enumerate(order)}
assert 'M' in order and len(order) == 18, order
for el in body:
    if el is tl_head:
        break
    for t in el.iter(W + 't'):
        if t.text and CIT.search(t.text):
            t.text = CIT.sub(lambda m: f'[{newnum[m.group(1)]}]', t.text)
refs, el = {}, tl_head.getnext()
while el is not None and el.tag == W + 'p' and re.match(r'\[(\d+)\]', ptext(el)):
    refs[re.match(r'\[(\d+)\]', ptext(el)).group(1)] = el; el = el.getnext()
assert len(refs) == 17
tpl = refs['9']                                   # mục Prity: chữ + một hyperlink DOI
m_el = copy.deepcopy(tpl)
url = mancer_text.split(' https://')[1]; url = 'https://' + url
txt = mancer_text.split(' https://')[0] + ' '
m_el.findall(W + 'r')[0].find(W + 't').text = '[M] ' + txt
h = m_el.find(W + 'hyperlink')
h.set(qn('r:id'), D.part.relate_to(url, RELATIONSHIP_TYPE.HYPERLINK, is_external=True))
ZW = '\u200b'
hu = url.split('://', 1)
h.find('.//' + W + 't').text = hu[0] + '://' + ZW + re.sub(r'([/.])(?=.)', r'\1' + ZW, hu[1])
refs['M'] = m_el
for k in list(refs):
    if refs[k].getparent() is not None:
        refs[k].getparent().remove(refs[k])
anchor = tl_head
for k in order:
    p = refs[k]; t0 = p.find('.//' + W + 't')
    t0.text = re.sub(r'^\[(\d+|M)\]\s*', '', t0.text); t0.text = f'[{newnum[k]}] ' + t0.text
    anchor.addnext(p); anchor = p

# ---------------- 5. gạch nối không ngắt cho nhãn Ban đầu-k / Điều chỉnh-k ----------------
nfix = 0
for t in list(body.iter(W + 't')):
    if not t.text or not re.search(r'(Ban đầu|Điều chỉnh)-\d', t.text):
        continue
    r = t.getparent()
    parts = re.split(r'(?<=Ban đầu)-(?=\d)|(?<=Điều chỉnh)-(?=\d)', t.text)
    t.text = parts[0]; t.set(XS, 'preserve'); prev = r
    for part in parts[1:]:
        nb = docx.oxml.parse_xml(r.xml); [nb.remove(c) for c in list(nb) if c.tag != W + 'rPr']
        nb.append(nb.makeelement(W + 'noBreakHyphen', {})); prev.addnext(nb); prev = nb
        nr = docx.oxml.parse_xml(r.xml); [nr.remove(c) for c in list(nr) if c.tag != W + 'rPr']
        tt = nr.makeelement(W + 't', {XS: 'preserve'}); tt.text = part; nr.append(tt); prev.addnext(nr); prev = nr
        nfix += 1

# ---------------- 6. danh mục hình/bảng: đồng bộ chữ, thêm 2 dòng ----------------
caps = {}
for p in body.iter(W + 'p'):
    if sty(p) in ('HinhAnh', 'BangBieu'):
        m = re.match(r'((Hình|Bảng) \d+\.\d+):', ptext(p))
        if m:
            caps[m.group(1)] = ptext(p)
toc9 = [p for p in body.iter(W + 'p') if re.match(r'(Hình|Bảng) \d+\.\d+:', ptext(p))
        and 'PAGEREF' in ''.join(x.text or '' for x in p.iter(W + 'instrText'))]
def entry_ts(p):
    h = p.find(W + 'hyperlink'); return [t for t in (h if h is not None else p).iter(W + 't') if t.text]
# danh mục cũ còn mang số bảng cũ đã được +1 ở bước 2 → khớp caps mới
for p in toc9:
    ts = entry_ts(p); lab = re.match(r'((Hình|Bảng) \d+\.\d+):', ''.join(t.text for t in ts)).group(1)
    if lab in caps:
        ts[0].text = caps[lab]
        for t in ts[1:-1]:
            t.text = ''
def add_entry(after, lab, bmname):
    src = [p for p in toc9 if ''.join(t.text for t in entry_ts(p)).startswith(after + ':')][0]
    p = copy.deepcopy(src)
    for hh in p.iter(W + 'hyperlink'):
        hh.set(qn('w:anchor'), bmname)
    for it in p.iter(W + 'instrText'):
        if 'PAGEREF' in it.text:
            it.text = f' PAGEREF {bmname} \\h '
    entry_ts(p)[0].text = caps[lab]; src.addnext(p)
add_entry('Bảng 3.7', 'Bảng 3.8', '_Toc900000021')
add_entry('Hình 3.16', 'Hình 3.17', '_Toc900000022')

# ---------------- 7. sửa theo QA Opus đợt 3 ----------------
Q = json.load(open(HERE / 'qa/sua.json', encoding='utf8'))
Q[2]['new'] = ('Kết quả cao hơn trên B một phần do B thiếu các cặp lớp dễ nhầm; vì 88% mẫu của B trùng đầu vào '
               'với A, kết quả trên B chủ yếu lặp lại bằng chứng từ A.')
for k, q in enumerate(Q):
    apply_replace(q['old'], q['new'], f'QA {k}')
for t in body.iter(W + 't'):                      # thống nhất 80/20 trong Bảng 3.8
    if t.text and '80:20' in t.text:
        t.text = t.text.replace('80:20', '80/20')

# Hình 3.8 (ma trận nhầm lẫn) 16 cm → 14 cm để tiêu đề 3.3.3 không bị đẩy sang trang mới sau Bảng 3.8
cap38 = caption_el('Hình 3.8:'); ip = cap38.getprevious()
for tag in ('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent',
            '{http://schemas.openxmlformats.org/drawingml/2006/main}ext'):
    for e in ip.iter(tag):
        if e.get('cx'):
            cx, cy = int(e.get('cx')), int(e.get('cy')); e.set('cx', str(int(cx * 14 / 16))); e.set('cy', str(int(cy * 14 / 16)))

D.save(out)
print('gạch nối không ngắt:', nfix)
print('\n'.join(log) if log else 'mọi thao tác khớp')
print('saved', out)
