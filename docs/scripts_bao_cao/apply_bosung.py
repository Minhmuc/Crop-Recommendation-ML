"""Áp phần bổ sung nội dung (viet1/ops.json: Ch.1–2; viet2/ops.json: Ch.3).
Sau khi chèn: đánh số lại mục, hình, bảng, công thức, trích dẫn; dựng lại mục lục và danh mục hình/bảng.
Công thức mới được ghi dạng '§EQ§<UnicodeMath>' — bước Word COM (build_eq.ps1) chuyển thành công thức thật."""
import copy, json, re, shutil, sys
from pathlib import Path
import docx
from docx.oxml.ns import qn
from docx.shared import Cm
from docx.text.paragraph import Paragraph
from docx.opc.constants import RELATIONSHIP_TYPE
from docx.oxml import parse_xml
from lxml import etree
sys.path.insert(0, str(Path(__file__).parent))
from eqs import omml

sys.stdout.reconfigure(encoding='utf8')
HERE = Path(__file__).parent
root = Path('D:/Crop-Recommendation-ML')
bak = root / 'backups/nhom08m_truoc_bo_sung_30.docx'
if not bak.exists():
    shutil.copy2(root / 'nhom08m.docx', bak)
out = Path(sys.argv[1])
D = docx.Document(bak)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
M = '{http://schemas.openxmlformats.org/officeDocument/2006/math}'
XS = '{http://www.w3.org/XML/1998/namespace}space'
body = D.element.body
IMG = {'lc_ab': root / 'docs/hinh_bao_cao/lc_ab.png', 'features_by_crop': root / 'docs/hinh_bao_cao/features_by_crop.png'}
sty = lambda p: (p.find(W + 'pPr/' + W + 'pStyle').get(qn('w:val')) if p.find(W + 'pPr/' + W + 'pStyle') is not None else '')
ws = lambda s: re.sub(r'\s+', ' ', s).strip()
src = open('C:/Users/nguye/AppData/Local/Temp/claude/8de2532993f94c08/2e61dde0-a818-4356-9ccb-2cca9776e61e/scratchpad/dot4/apply_dot4.py', encoding='utf8').read()
exec(src.split('def paras():')[0].split('log = []')[1])          # norm_map, replace_norm
ptext = lambda el: ''.join((t.text or '') if t.tag == W + 't' else '-' for t in el.iter(W + 't', W + 'noBreakHyphen'))
log = []

def paras():
    return [p for p in body.iter(W + 'p') if 'toc' not in sty(p).lower()]

def find_one(s, mode):
    s = ws(s)
    if mode == 'start':
        c = [p for p in paras() if norm_map(p)[0].startswith(s)]
    else:
        c = [p for p in paras() if s in norm_map(p)[0]]
    return c[0] if len(c) == 1 else (None, len(c))

def caption(prefix):
    c = [p for p in body.iter(W + 'p') if ptext(p).startswith(prefix) and sty(p) in ('HinhAnh', 'BangBieu')]
    return c[0] if len(c) == 1 else None

# ---------- mẫu ----------
T_P = [p for p in paras() if sty(p) == 'NoiDung' and ptext(p).startswith('Học máy')][0]
T_H2 = [p for p in paras() if sty(p) == 'Heading2' and ptext(p).startswith('1.4.')][0]
T_H3 = [p for p in paras() if sty(p) == 'Heading3' and ptext(p).startswith('1.4.1.')][0]
T_EQ = [p for p in paras() if '(2.4)' in ptext(p) and list(p.iter(M + 'oMath'))][0]
T_CAP_T = caption('Bảng 3.7:'); T_CAP_F = caption('Hình 3.6:')
bm = [max(int(b.get(qn('w:id'))) for b in body.iter(W + 'bookmarkStart')) + 1]
NEWBM = [900000100]

def clean_copy(tpl, text):
    p = copy.deepcopy(tpl)
    for x in (list(p.iter(W + 'bookmarkStart')) + list(p.iter(W + 'bookmarkEnd')) + list(p.iter(W + 'noBreakHyphen'))
              + list(p.iter(W + 'sectPr')) + list(p.iter(W + 'pageBreakBefore')) + list(p.iter(W + 'br'))
              + list(p.iter(W + 'lastRenderedPageBreak'))):
        x.getparent().remove(x)
    for x in list(p.iter(M + 'oMath')) + list(p.iter(W + 'drawing')):
        x.getparent().remove(x)
    rs = p.findall(W + 'r')
    for r in rs[1:]:
        p.remove(r)
    if not rs:
        r = p.makeelement(W + 'r', {}); p.append(r); rs = [r]
    r = rs[0]
    for c in list(r):
        if c.tag != W + 'rPr':
            r.remove(c)
    t = r.makeelement(W + 't', {XS: 'preserve'}); t.text = text; r.append(t)
    return p

def add_bookmark(p):
    name = f'_Toc{NEWBM[0]}'; NEWBM[0] += 1
    rs = p.findall(W + 'r')
    s = p.makeelement(W + 'bookmarkStart', {qn('w:id'): str(bm[0]), qn('w:name'): name})
    e = p.makeelement(W + 'bookmarkEnd', {qn('w:id'): str(bm[0])}); bm[0] += 1
    rs[0].addprevious(s); rs[-1].addnext(e)
    return name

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
    ts[0].text = str(text); ts[0].set(XS, 'preserve')
    for t in ts[1:]:
        t.getparent().remove(t)

def make_table(header, rows, widths):
    n = len(header)
    ch1 = [q for q in body if q.tag == W + 'p' and sty(q) == 'Heading1' and ptext(q).strip().startswith('CHƯƠNG 1')][0]
    after_ch1 = [q for q in ch1.itersiblings() if q.tag == W + 'tbl']
    cands = [t for t in after_ch1 if len(t.find(W + 'tr').findall(W + 'tc')) == n
             and all(len(tr.findall(W + 'tc')) == n for tr in t.findall(W + 'tr'))]
    if cands:
        tbl = copy.deepcopy(cands[0])
    else:                                         # dựng từ bảng 2 cột rồi nhân cột
        base = [t for t in after_ch1 if all(len(tr.findall(W + 'tc')) == 2 for tr in t.findall(W + 'tr'))][0]
        tbl = copy.deepcopy(base)
        for tr in tbl.findall(W + 'tr'):
            last = tr.findall(W + 'tc')[-1]
            for _ in range(n - 2):
                tr.append(copy.deepcopy(last))
        g = tbl.find(W + 'tblGrid'); lastg = g.findall(W + 'gridCol')[-1]
        for _ in range(n - 2):
            g.append(copy.deepcopy(lastg))
    for tr in tbl.findall(W + 'tr'):              # bỏ gộp ô của mẫu
        for gs in list(tr.iter(W + 'gridSpan')) + list(tr.iter(W + 'vMerge')):
            gs.getparent().remove(gs)
    trs = tbl.findall(W + 'tr'); hdr, data = trs[0], trs[1]
    for tr in trs[1:]:
        tbl.remove(tr)
    for tc, h in zip(hdr.findall(W + 'tc'), header):
        set_cell(tc, h)
        hp = tc.find(W + 'p'); ppr = hp.find(W + 'pPr')
        if ppr is None:
            ppr = hp.makeelement(W + 'pPr', {}); hp.insert(0, ppr)
        for x in ppr.findall(W + 'jc'):
            ppr.remove(x)
        ppr.append(ppr.makeelement(W + 'jc', {qn('w:val'): 'center'}))
        for r in hp.findall(W + 'r'):
            rpr = r.find(W + 'rPr')
            if rpr is None:
                rpr = r.makeelement(W + 'rPr', {}); r.insert(0, rpr)
            if rpr.find(W + 'b') is None:
                rpr.insert(0, rpr.makeelement(W + 'b', {}))
    for row in rows:
        tr = copy.deepcopy(data)
        for kn in list(tr.iter(W + 'keepNext')):
            kn.getparent().remove(kn)
        for tc, v in zip(tr.findall(W + 'tc'), row):
            set_cell(tc, v)
        tbl.append(tr)
    trPr = hdr.find(W + 'trPr')
    if trPr is None:
        trPr = hdr.makeelement(W + 'trPr', {}); hdr.insert(0, trPr)
    if trPr.find(W + 'tblHeader') is None:
        trPr.append(trPr.makeelement(W + 'tblHeader', {}))
    if widths:
        tw = [int(c / 2.54 * 1440) for c in widths]
        for gc, w in zip(tbl.find(W + 'tblGrid').findall(W + 'gridCol'), tw):
            gc.set(qn('w:w'), str(w))
        for tr in tbl.findall(W + 'tr'):
            for tc, w in zip(tr.findall(W + 'tc'), tw):
                tcw = tc.find(W + 'tcPr/' + W + 'tcW')
                if tcw is not None:
                    tcw.set(qn('w:w'), str(w)); tcw.set(qn('w:type'), 'dxa')
    return tbl

def image_para(anchor_el, key):
    tmp = Paragraph(anchor_el, D._body).insert_paragraph_before()
    tmp.alignment = 1; tmp.paragraph_format.keep_with_next = True
    tmp.add_run().add_picture(str(IMG[key]), width=Cm(WID[key]))
    return tmp._p

SUBRE = re.compile(r'(?<![\w.])([A-Za-zμσηū]̂?|TP|FP|FN)_([A-Za-z0-9]{1,2})(²?)(?![\w_])')
def subscriptify(p):
    r0 = p.findall(W + 'r')[0]; t0 = r0.find(W + 't'); s = t0.text.replace('σ²_cj', 'σ_cj²')
    if not SUBRE.search(s):
        return
    parts, pos = [], 0
    for m in SUBRE.finditer(s):
        parts += [(s[pos:m.start()] + m.group(1), None), (m.group(2), 'subscript')]
        if m.group(3):
            parts.append(('2', 'superscript'))
        pos = m.end()
    parts.append((s[pos:], None))
    anchor = r0
    for txt, va in parts:
        if not txt:
            continue
        r = copy.deepcopy(r0); r.find(W + 't').text = txt
        if va:
            rpr = r.find(W + 'rPr')
            if rpr is None:
                rpr = r.makeelement(W + 'rPr', {}); r.insert(0, rpr)
            rpr.append(rpr.makeelement(W + 'vertAlign', {qn('w:val'): va}))
        anchor.addnext(r); anchor = r
    p.remove(r0)

NEW_HEAD = {}                                     # key -> paragraph
def build_blocks(blocks, after):
    cur = after
    for b in blocks:
        t = b['t']
        if t in ('h2', 'h3'):
            p = clean_copy(T_H2 if t == 'h2' else T_H3, '§H§ ' + b['text'])
            if b.get('key'):
                NEW_HEAD[b['key']] = p
            add_bookmark(p)
            cur.addnext(p); cur = p
        elif t == 'p':
            p = clean_copy(T_P, b['text']); subscriptify(p); cur.addnext(p); cur = p
        elif t == 'eq':
            p = copy.deepcopy(T_EQ)
            for c in list(p):
                if c.tag != W + 'pPr':
                    p.remove(c)
            r1 = p.makeelement(W + 'r', {}); r1.append(r1.makeelement(W + 'tab', {})); p.append(r1)
            p.append(parse_xml(etree.tostring(omml(b['key']))))
            r2 = p.makeelement(W + 'r', {}); r2.append(r2.makeelement(W + 'tab', {}))
            tt = r2.makeelement(W + 't', {XS: 'preserve'}); tt.text = '{E:' + b['key'] + '}'; r2.append(tt); p.append(r2)
            cur.addnext(p); cur = p
        elif t == 'table':
            cap = clean_copy(T_CAP_T, b['caption']); add_bookmark(cap)
            tbl = make_table(b['header'], b['rows'], b.get('widths_cm'))
            cur.addnext(cap); cap.addnext(tbl); cur = tbl
        elif t == 'fig':
            nxt = cur.getnext()
            img = image_para(nxt, b['image']) if nxt is not None else None
            cap = clean_copy(T_CAP_F, b['caption']); add_bookmark(cap)
            cur.addnext(img); img.addnext(cap); cur = cap
        else:
            log.append('khối lạ ' + t)

# ---------- áp ops ----------
OPS = []
ALIAS = {}
WID = {'lc_ab': 15.5, 'features_by_crop': 15.5}
for w in ('viet1', 'viet2'):
    for op in json.load(open(HERE / w / 'ops.json', encoding='utf8')):
        op['_w'] = w; OPS.append(op)
order = {'replace': 0, 'delete_para': 1, 'delete_eq': 2, 'replace_fig': 3, 'insert_after': 4, 'move_fig': 5}
OPS.sort(key=lambda o: order.get(o['op'], 9))
for k, op in enumerate(OPS):
    o, tag = op['op'], f"{op['_w']}#{k}"
    if o == 'replace':
        r = find_one(op['old'], 'in')
        if isinstance(r, tuple) or not replace_norm(r, op['old'], op['new']):
            log.append(f'KHÔNG KHỚP replace [{tag}] {op["old"][:70]}')
    elif o == 'delete_para':
        r = find_one(op['startswith'], 'start')
        if isinstance(r, tuple):
            log.append(f'KHÔNG KHỚP delete_para [{tag}] {op["startswith"][:70]}')
        else:
            r.getparent().remove(r)
    elif o == 'delete_eq':
        c = [p for p in paras() if list(p.iter(M + 'oMath')) and ptext(p).strip().endswith(op['label'])]
        if len(c) != 1:
            log.append(f'KHÔNG KHỚP delete_eq [{tag}] {op["label"]}')
        else:
            c[0].getparent().remove(c[0])
    elif o == 'replace_fig':
        cap = caption(op['caption_startswith'])
        if cap is None:
            log.append(f'KHÔNG KHỚP replace_fig [{tag}]'); continue
        ip = cap.getprevious()
        blip = list(ip.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}blip'))[0]
        D.part.related_parts[blip.get(qn('r:embed'))]._blob = open(IMG[op['image']], 'rb').read()
        from PIL import Image
        w_, h_ = Image.open(IMG[op['image']]).size
        for tg in ('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent',
                   '{http://schemas.openxmlformats.org/drawingml/2006/main}ext'):
            for e in ip.iter(tg):
                if e.get('cx'):
                    wc = Cm(WID[op['image']]); e.set('cx', str(int(wc))); e.set('cy', str(int(wc * h_ / w_)))
        mo = re.match(r'(Hình|Bảng) (\d+)\.(\d+):', ptext(cap))
        km = re.search(r'\{F:(\w+)\}', op['caption'])
        if km:
            ALIAS[km.group(1)] = (mo.group(1), int(mo.group(2)), int(mo.group(3)))
        replace_norm(cap, norm_map(cap)[0], re.sub(r'\{F:\w+\}', f'{mo.group(2)}.{mo.group(3)}', op['caption']))
    elif o == 'move_fig':
        cap = caption(op['caption_startswith']); a = find_one(op['after_anchor'], 'start')
        if cap is None or isinstance(a, tuple):
            log.append(f'KHÔNG KHỚP move_fig [{tag}]'); continue
        ip = cap.getprevious()
        a.addnext(ip); ip.addnext(cap)
    elif o == 'insert_after':
        a = find_one(op['anchor'], 'start')
        if isinstance(a, tuple):
            a = find_one(op['anchor'], 'in')
        if isinstance(a, tuple):
            log.append(f'KHÔNG KHỚP insert_after [{tag}] {op["anchor"][:70]}'); continue
        build_blocks(op['blocks'], a)

# ---------- đánh số lại mục ----------
HMAP, SKEY = {}, {}
ch = s2 = s3 = 0
for p in paras():
    st = sty(p); t = ptext(p).strip()
    if st == 'Heading1':
        m = re.match(r'CHƯƠNG (\d+)\.', t)
        if m:
            ch = int(m.group(1)); s2 = s3 = 0
        else:
            ch = 0
        continue
    if not ch or st not in ('Heading2', 'Heading3'):
        continue
    if st == 'Heading2':
        s2 += 1; s3 = 0; new = f'{ch}.{s2}'
    else:
        s3 += 1; new = f'{ch}.{s2}.{s3}'
    if t.startswith('§H§ '):
        replace_norm(p, '§H§', new + '.')
        for k, hp in NEW_HEAD.items():
            if hp is p:
                SKEY[k] = new
    else:
        m = re.match(r'(\d+(?:\.\d+)+)\.\s', t)
        if m and m.group(1) != new:
            HMAP[m.group(1)] = new
            replace_norm(p, m.group(1) + '.', new + '.')
print('mục đổi số:', HMAP)

# ---------- đánh số lại hình, bảng ----------
CMAP, NEWKEY = {}, {}
cnt = {}
for p in body.iter(W + 'p'):
    if sty(p) not in ('HinhAnh', 'BangBieu'):
        continue
    t = ptext(p)
    m = re.match(r'(Hình|Bảng) (\d+)\.(\d+):', t) or re.match(r'(Hình|Bảng) \{([TF]):(\w+)\}:', t)
    if not m:
        continue
    kind = m.group(1)
    chap = None
    # chương của caption = chương của tiêu đề CHƯƠNG gần nhất phía trên
    for q in p.itersiblings(preceding=True):
        if q.tag == W + 'p' and sty(q) == 'Heading1':
            mm = re.match(r'CHƯƠNG (\d+)\.', ptext(q).strip()); chap = int(mm.group(1)) if mm else None
            break
    if chap is None:
        continue
    cnt[(kind, chap)] = cnt.get((kind, chap), 0) + 1
    newlab = f'{kind} {chap}.{cnt[(kind, chap)]}'
    if m.group(2) in ('T', 'F'):
        NEWKEY[(m.group(2), m.group(3))] = f'{chap}.{cnt[(kind, chap)]}'
        replace_norm(p, f'{kind} {{{m.group(2)}:{m.group(3)}}}', newlab)
    else:
        CMAP[(kind, int(m.group(2)), int(m.group(3)))] = newlab
        oldlab = f'{kind} {m.group(2)}.{m.group(3)}'
        if oldlab != newlab:
            replace_norm(p, oldlab + ':', newlab + ':')
for k, v in ALIAS.items():
    NEWKEY[('F', k)] = CMAP.get(v, f'{v[0]} {v[1]}.{v[2]}').split(' ')[1]
# ---------- công thức ----------
EMAP, EKEY = {}, {}
ecnt = {}
chap = 0
for el in body:
    if el.tag != W + 'p':
        continue
    t = ptext(el).strip()
    if sty(el) == 'Heading1':
        mm = re.match(r'CHƯƠNG (\d+)\.', t); chap = int(mm.group(1)) if mm else 0
        continue
    mk = re.search(r'\{E:(\w+)\}\s*$', t); mo = re.search(r'\((\d+)\.(\d+)\)\s*$', t)
    if chap and (mk or (mo and list(el.iter(M + 'oMath')))):
        ecnt[chap] = ecnt.get(chap, 0) + 1
        new = f'({chap}.{ecnt[chap]})'
        if mk:
            EKEY[mk.group(1)] = new; replace_norm(el, '{E:' + mk.group(1) + '}', new)
        else:
            old = f'({mo.group(1)}.{mo.group(2)})'
            if old != new:
                EMAP[old] = new; replace_norm(el, old, new)
print('công thức đổi số:', EMAP, '| mới:', EKEY)

# ---------- thay dẫn chiếu trong lời văn ----------
RX = re.compile(r'(Hình|Bảng) (\d+)\.(\d+)|([Mm]ục )(\d+(?:\.\d+)+)|(công thức )\((\d+\.\d+)\)|\{([TFES]):(\w+)\}')
def repl_of(m):
    if m.group(1):
        return CMAP.get((m.group(1), int(m.group(2)), int(m.group(3))))
    if m.group(4):
        return m.group(4) + HMAP[m.group(5)] if m.group(5) in HMAP else None
    if m.group(6):
        e = '(' + m.group(7) + ')'
        return m.group(6) + EMAP[e] if e in EMAP else None
    k, key = m.group(8), m.group(9)
    if k in 'TF':
        return NEWKEY.get((k, key))
    if k == 'E':
        return EKEY.get(key)
    return SKEY.get(key)
def replace_span(p, a, b, new):
    s, idx, chars = norm_map(p)
    by_tok, first = {}, None
    for k in range(idx[a], idx[b - 1] + 1):
        ch, tk, i = chars[k]
        by_tok.setdefault(id(tk), [tk, []])[1].append(i)
        if first is None and tk.tag == W + 't':
            first = tk
    for _, (tk, offs) in by_tok.items():
        if tk.tag == W + 'noBreakHyphen':
            tk.getparent().remove(tk); continue
        lo, hi = min(offs), max(offs) + 1
        tk.text = tk.text[:lo] + (new if tk is first else '') + tk.text[hi:]
        tk.set(XS, 'preserve')
nref = 0
for p in list(body.iter(W + 'p')):
    if sty(p) in ('HinhAnh', 'BangBieu') or sty(p).startswith('Heading') or 'toc' in sty(p).lower():
        continue
    s = norm_map(p)[0]
    for m in reversed(list(RX.finditer(s))):
        new = repl_of(m)
        if new is not None and new != m.group(0):
            replace_span(p, m.start(), m.end(), new); nref += 1
print('dẫn chiếu đổi:', nref)

# ---------- trích dẫn: thêm McNemar [MC] ----------
tl_head = [p for p in body.iter(W + 'p') if ptext(p).strip() == 'TÀI LIỆU THAM KHẢO' and sty(p) == 'Heading1'][0]
CIT = re.compile(r'\[(\d+|MC)\]')
corder = []
for el in body:
    if el is tl_head:
        break
    for t in el.iter(W + 't'):
        for m in CIT.finditer(t.text or ''):
            if m.group(1) not in corder:
                corder.append(m.group(1))
refs, el = {}, tl_head.getnext()
while el is not None and el.tag == W + 'p' and re.match(r'\[(\d+)\]', ptext(el)):
    refs[re.match(r'\[(\d+)\]', ptext(el)).group(1)] = el; el = el.getnext()
if 'MC' in corder:
    m_el = copy.deepcopy(refs['9'])
    m_el.findall(W + 'r')[0].find(W + 't').text = ('[MC] Q. McNemar (1947), Note on the Sampling Error of the Difference '
                                                    'Between Correlated Proportions or Percentages, Psychometrika, 12(2), tr. 153–157. ')
    h = m_el.find(W + 'hyperlink'); url = 'https://doi.org/10.1007/BF02295996'
    h.set(qn('r:id'), D.part.relate_to(url, RELATIONSHIP_TYPE.HYPERLINK, is_external=True))
    ZW = '\u200b'
    h.find('.//' + W + 't').text = 'https://' + ZW + re.sub(r'([/.])(?=.)', r'\1' + ZW, 'doi.org/10.1007/BF02295996')
    refs['MC'] = m_el
missing = [k for k in refs if k not in corder]
if missing:
    log.append(f'TLTK không còn được trích: {missing}')
newnum = {k: i + 1 for i, k in enumerate(corder)}
for el in body:
    if el is tl_head:
        break
    for t in el.iter(W + 't'):
        if t.text and CIT.search(t.text):
            t.text = CIT.sub(lambda m: f'[{newnum[m.group(1)]}]', t.text)
for k in list(refs):
    if refs[k].getparent() is not None:
        refs[k].getparent().remove(refs[k])
anchor = tl_head
for k in corder + missing:
    p = refs[k]; t0 = p.find('.//' + W + 't')
    t0.text = re.sub(r'^\[(\d+|MC)\]\s*', '', t0.text); t0.text = f'[{newnum.get(k, k)}] ' + t0.text
    anchor.addnext(p); anchor = p
print('TLTK:', len(corder), 'mục')

# ---------- sửa sau QA ----------
from post_fix import R as PR, RALL, DEL
for old, new in RALL:
    for p in list(body.iter(W + 'p')):
        if 'toc' in sty(p).lower():
            continue
        s = norm_map(p)[0]
        for m in reversed(list(re.finditer(re.escape(old), s))):
            replace_span(p, m.start(), m.end(), new)
for old, new in PR:
    r = find_one(old, 'in')
    if isinstance(r, tuple) or not replace_norm(r, old, new):
        log.append('POST KHÔNG KHỚP: ' + old[:70])
for d in DEL:
    r = find_one(d, 'start')
    if isinstance(r, tuple):
        log.append('POST DEL KHÔNG KHỚP: ' + d[:60])
    else:
        r.getparent().remove(r)
# 3.4.5: bảng 3.20 -> đoạn A -> Hình 3.9 -> đoạn B
pA = find_one('Khung trái của Hình 3.9', 'start'); pB = find_one('Trên B (khung phải của Hình 3.9)', 'start')
cap9 = caption('Hình 3.9:')
if isinstance(pA, tuple) or isinstance(pB, tuple) or cap9 is None:
    log.append('POST: không sắp lại được 3.4.5')
else:
    img9 = cap9.getprevious()
    pB.addprevious(pA); pB.addprevious(img9); pB.addprevious(cap9)

# kích thước hình (cm chiều rộng) để dàn trang
def resize(prefix, wcm):
    c = caption(prefix)
    for e in list(c.getprevious().iter('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent')) +              list(c.getprevious().iter('{http://schemas.openxmlformats.org/drawingml/2006/main}ext')):
        if e.get('cx'):
            k = Cm(wcm) / int(e.get('cx')); e.set('cx', str(int(Cm(wcm)))); e.set('cy', str(int(int(e.get('cy')) * k)))
for pf, wcm in (('Hình 2.3:', 16), ('Hình 1.7:', 11), ('Hình 1.9:', 11), ('Hình 3.5:', 14), ('Hình 3.9:', 14.5)):
    resize(pf, wcm)
# Bảng 3.11 lên trước Hình 3.6 để lấp trang
c311 = caption('Bảng 3.11:'); t311 = c311.getnext(); c36 = caption('Hình 3.6:'); i36 = c36.getprevious()
i36.addprevious(c311); i36.addprevious(t311)

# ---------- dựng lại mục lục và danh mục ----------
def heading_bm(p):
    b = p.find(W + 'bookmarkStart')
    return b.get(qn('w:name')) if b is not None and b.get(qn('w:name')).startswith('_Toc') else add_bookmark(p)
def entry_from(tpl, text, bmname):
    e = copy.deepcopy(tpl)
    for h in e.iter(W + 'hyperlink'):
        h.set(qn('w:anchor'), bmname)
    for it in e.iter(W + 'instrText'):
        if 'PAGEREF' in it.text:
            it.text = f' PAGEREF {bmname} \\h '
    h = e.find(W + 'hyperlink'); ts = [t for t in h.iter(W + 't') if t.text]
    ts[0].text = text
    for t in ts[1:-1]:
        t.text = ''
    return e
def rebuild(entries_sel, items, level_tpl):
    ents = entries_sel()
    first, rest = ents[0], ents[1:]
    tpls = {}
    for e in rest:
        tpls.setdefault(sty(e), e)
    after = first
    for e in rest:
        e.getparent().remove(e)
    for lvl, text, bmname in items[1:]:
        e = entry_from(tpls.get(level_tpl(lvl)) or tpls[next(iter(tpls))], text, bmname)
        after.addnext(e); after = e
# mục lục
heads = []
for p in body.iter(W + 'p'):
    st = sty(p)
    if st in ('Heading1', 'Heading2', 'Heading3') and ptext(p).strip() and ptext(p).strip() != 'MỤC LỤC':
        heads.append((st, ptext(p).strip(), heading_bm(p)))
rebuild(lambda: [p for p in body.iter(W + 'p') if sty(p) in ('TOC1', 'TOC2', 'TOC3')], heads,
        lambda st: {'Heading1': 'TOC1', 'Heading2': 'TOC2', 'Heading3': 'TOC3'}[st])
# danh mục hình, bảng
for kind in ('Hình', 'Bảng'):
    caps = [(None, ptext(p), heading_bm(p)) for p in body.iter(W + 'p')
            if sty(p) in ('HinhAnh', 'BangBieu') and re.match(kind + r' \d+\.\d+:', ptext(p))]
    sel = lambda kind=kind: [p for p in body.iter(W + 'p') if sty(p) == 'TOC9' and ptext(p).startswith(kind + ' ')]
    rebuild(sel, caps, lambda st: 'TOC9')

D.save(out)
left = [t.text for t in body.iter(W + 't') if t.text and re.search(r'\{[TFESM]C?:|\[MC\]|§H§', t.text)]
print('placeholder còn sót:', left[:5])
print('\n'.join(log) if log else 'mọi thao tác khớp')
print('saved', out)
