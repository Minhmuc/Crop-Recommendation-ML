"""Đổi chỉ số trong bảng sang phần trăm, 2 chữ số (quy ước người dùng duyệt 01/12/2026)."""
import re, sys
import docx
from docx.oxml.ns import qn
sys.stdout.reconfigure(encoding='utf8')
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
XS = '{http://www.w3.org/XML/1998/namespace}space'
txt = lambda el: ''.join(x.text or '' for x in el.iter(W + 't'))
pt = lambda v, d=2: f'{v:.{d}f}'.replace('.', ',')
NUM = re.compile(r'\d+,\d+')

# số ở ranh giới làm tròn: tra giá trị gốc chưa làm tròn trong CSV/cv_results (01/12/2026)
OVR = {'0,99375': '99,38', '0,00455': '0,45', '0,99815': '99,82', '0,01165': '1,16', '0,00365': '0,36',
       '0,97855': '97,85', '0,99425': '99,42', '0,98295': '98,30', '0,98865': '98,86', '0,94745': '94,75',
       '0,87805': '87,80', '0,97785': '97,79', '0,97805': '97,80', '0,97045': '97,05', '0,99365': '99,37',
       '0,98075': '98,08', '0,85795': '85,80'}

def conv_num(s, d=2):
    if d == 2 and s in OVR:
        return OVR[s]
    return pt(float(s.replace(',', '.')) * 100, d)

def conv_cell_text(t, mode):
    if not t.strip() or t.strip() == '-':
        return t
    if mode == 'pr':                                   # "0,86486 (0,941/0,800)" | "1,00000"
        m = re.fullmatch(r'\s*(\d,\d+)\s*(?:\((\d,\d+)/(\d,\d+)\))?\s*', t)
        assert m, t
        out = conv_num(m.group(1))
        if m.group(2):
            out += f' ({conv_num(m.group(2), 1)}/{conv_num(m.group(3), 1)})'
        return out
    if mode == 'pct':                                  # "97,73%" -> "97,73"
        return t.replace('%', '').strip()
    # mode 'v': số đơn hoặc "a ± b", có thể kèm "*"
    return NUM.sub(lambda m: conv_num(m.group(0)), t)

def set_text(tc, new):
    ts = [x for x in tc.iter(W + 't')]
    ts[0].text = new; ts[0].set(XS, 'preserve')
    for x in ts[1:]:
        x.text = ''

def add_pct_header(tc):
    ts = [x for x in tc.iter(W + 't') if x.text]
    if '(%)' not in txt(tc):
        ts[-1].text = ts[-1].text.rstrip() + ' (%)'

# bảng -> {cột: mode}, cột tiêu đề cần thêm (%), có đổi caption không
SPEC = {
    'Bảng 3.5:': ({2: 'v', 3: 'v', 4: 'v'}, [2, 3, 4], None),
    'Bảng 3.6:': ({2: 'v', 3: 'v'}, [2, 3], None),
    'Bảng 3.7:': ({2: 'v', 3: 'v', 4: 'v', 5: 'v', 6: 'v'}, [], ('F1 macro từng fold', 'F1 macro (%) từng fold')),
    'Bảng 3.9:': ({2: 'pct', 3: 'v'}, [2, 3], None),
    'Bảng 3.13:': ({2: 'pr', 3: 'pr', 4: 'pr', 5: 'pr'}, [], ('F1 (precision/recall) theo lớp', 'F1 (precision/recall) theo lớp, tính bằng %,')),
    'Bảng 3.16:': ({2: 'v', 3: 'v'}, [], ('F1 macro kiểm định chéo cao nhất', 'F1 macro (%) kiểm định chéo cao nhất')),
    'Bảng 3.18:': ({3: 'v', 4: 'v', 5: 'v'}, [3, 4, 5], None),
    'Bảng 3.20:': ({2: 'v', 3: 'v'}, [2, 3], None),
}

def run(D):
    body = D.element.body
    els = list(body)
    log = []
    for i, el in enumerate(els):
        if el.tag != W + 'p':
            continue
        t = txt(el)
        key = next((k for k in SPEC if t.startswith(k)), None)
        if not key:
            continue
        cols, hdr, cap = SPEC[key]
        if cap:
            ts = [x for x in el.iter(W + 't') if x.text and cap[0] in x.text]
            assert ts, (key, cap)
            ts[0].text = ts[0].text.replace(cap[0], cap[1])
        tbl = el.getnext()
        if tbl is None or tbl.tag != W + 'tbl':
            continue
        rows = tbl.findall(W + 'tr')
        for c in hdr:
            add_pct_header(rows[0].findall(W + 'tc')[c])
        n = 0
        for tr in rows[1:]:
            tcs = tr.findall(W + 'tc')
            for c, mode in cols.items():
                if c < len(tcs):
                    old = txt(tcs[c]); new = conv_cell_text(old, mode)
                    if new != old:
                        set_text(tcs[c], new); n += 1
        log.append(f'{key} {n} ô')
    return log

if __name__ == '__main__':
    D = docx.Document(sys.argv[1]); print(run(D)); D.save(sys.argv[2])
