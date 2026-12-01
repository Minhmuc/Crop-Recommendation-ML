"""Bỏ ngày quy trình trong thân bài; chuyển khai báo AI sang Phụ lục B (bảng); thay Hình 2.1, 2.2 bằng bản draw.io."""
import copy, shutil, sys
from pathlib import Path
import docx
from docx.oxml.ns import qn
from PIL import Image

sys.stdout.reconfigure(encoding='utf8')
root = Path('D:/Crop-Recommendation-ML')
src = root / 'nhom08m.docx'
bak = root / 'backups/nhom08m_truoc_ngay_ai_20.docx'
out = Path(sys.argv[1])
if not bak.exists():
    shutil.copy2(src, bak)
D = docx.Document(bak)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
XS = '{http://www.w3.org/XML/1998/namespace}space'
body = D.element.body
ptext = lambda el: ''.join(t.text or '' for t in el.iter(W + 't'))
sty = lambda p: (p.find(W + 'pPr/' + W + 'pStyle').get(qn('w:val')) if p.find(W + 'pPr/' + W + 'pStyle') is not None else '')

def replace_in(el, old, new):
    ts = [t for t in el.iter(W + 't') if t.text]
    full = ''.join(t.text for t in ts); a = full.index(old); b = a + len(old); pos = 0; first = True
    for t in ts:
        s, e = pos, pos + len(t.text); pos = e
        if e <= a or s >= b:
            continue
        lo, hi = max(a, s) - s, min(b, e) - s
        t.text = (t.text[:lo] + new + t.text[hi:]) if first else (t.text[:lo] + t.text[hi:]); first = False
        t.set(XS, 'preserve')

def fix(old, new):
    hits = [p for p in body.iter(W + 'p') if old in ptext(p) and 'toc' not in sty(p).lower()]
    assert len(hits) == 1, (old, len(hits)); replace_in(hits[0], old, new)

# 1. bỏ ngày quy trình, giữ nội dung
fix('Đối chiếu mã băm SHA-256 ngày 08/11/2026 xác nhận', 'Đối chiếu mã băm SHA-256 xác nhận')
fix('ghi phiên bản 1, cập nhật 19/12/2020 và giấy phép', 'ghi phiên bản 1 và giấy phép')
fix('Ngày 23/11/2026, notebook được chạy lại', 'Notebook được chạy lại')
rows = [tr for tr in body.iter(W + 'tr') if ptext(tr).startswith('Ngày nhóm tải dữ liệu')]
assert len(rows) == 1; rows[0].getparent().remove(rows[0])

# 2. bỏ đoạn khai báo AI ở KẾT LUẬN
ai = [p for p in body.iter(W + 'p') if ptext(p).startswith('Công cụ AI hỗ trợ soạn')]
assert len(ai) == 1; ai[0].getparent().remove(ai[0])

# 3. Phụ lục A / B
subA = [p for p in body.iter(W + 'p') if ptext(p).strip() == 'Mã nguồn và các tệp chính']
assert len(subA) == 1; subA = subA[0]
replace_in(subA, 'Mã nguồn và các tệp chính', 'Phụ lục A. Mã nguồn và các tệp chính')
plA_tbl = [t for t in body.iter(W + 'tbl') if ptext(t.find(W + 'tr')).startswith('Tệp hoặc thư mục')][0]
intro_tpl = [p for p in body.iter(W + 'p') if ptext(p).startswith('Bảng PL.1 liệt kê')][0]
cap_tpl = [p for p in body.iter(W + 'p') if ptext(p).startswith('Bảng PL.1:')][0]

def para_from(tpl, text):
    p = copy.deepcopy(tpl)
    for b in list(p.iter(W + 'bookmarkStart')) + list(p.iter(W + 'bookmarkEnd')):
        b.getparent().remove(b)
    ts = list(p.iter(W + 't')); ts[0].text = text; ts[0].set(XS, 'preserve')
    for t in ts[1:]:
        t.getparent().remove(t)
    return p

subB = para_from(subA, 'Phụ lục B. Khai báo sử dụng công cụ AI')
pPr = subB.find(W + 'pPr')
if pPr.find(W + 'spacing') is None:
    pPr.append(pPr.makeelement(W + 'spacing', {qn('w:before'): '240'}))
introB = para_from(intro_tpl, 'Nhóm dùng công cụ AI như một công cụ hỗ trợ. Mọi quyết định về bài toán, dữ liệu, '
                              'mô hình và nội dung báo cáo, việc chạy thực nghiệm và kiểm chứng số liệu do nhóm '
                              'thực hiện và chịu trách nhiệm (Bảng PL.2).')
capB = para_from(cap_tpl, 'Bảng PL.2: Phạm vi sử dụng công cụ AI và phần do nhóm thực hiện')

tpl3 = [t for t in body.iter(W + 'tbl') if ptext(t.find(W + 'tr')).startswith('Bước') and len(t.find(W + 'tr').findall(W + 'tc')) == 3][0]
tbl = copy.deepcopy(tpl3)
trs = tbl.findall(W + 'tr')
for tr in trs[2:]:
    tbl.remove(tr)
def set_lines(tc, lines):
    ps = tc.findall(W + 'p')
    for p in ps[1:]:
        tc.remove(p)
    base = ps[0]
    for i, line in enumerate(lines):
        p = base if i == 0 else copy.deepcopy(base)
        ts = list(p.iter(W + 't')); ts[0].text = line; ts[0].set(XS, 'preserve')
        for t in ts[1:]:
            t.getparent().remove(t)
        if i:
            tc.append(p)
hdr, row = trs[0], trs[1]
for tc, h in zip(hdr.findall(W + 'tc'), ['Công cụ', 'Phạm vi sử dụng (hỗ trợ)', 'Phần do nhóm thực hiện và kiểm chứng']):
    set_lines(tc, [h])
cells = row.findall(W + 'tc')
set_lines(cells[0], ['Claude (Anthropic)'])
set_lines(cells[1], ['- Gợi ý và rà soát mã notebook, ứng dụng minh họa theo yêu cầu của nhóm.',
                     '- Gợi ý cách trình bày, diễn giải các bảng kết quả đã có và biên tập văn bản.',
                     '- Tính bổ sung kiểm định McNemar, η² và độ nhọn dư từ kết quả đã lưu.'])
set_lines(cells[2], ['- Xác định bài toán, chọn dữ liệu, mô hình và hướng tiếp cận.',
                     '- Quyết định cách xử lý dữ liệu và cấu hình thực nghiệm; đọc hiểu, chỉnh sửa, quyết định giữ hay bỏ từng đoạn mã và văn bản.',
                     '- Tự chạy notebook, lưu kết quả, đối chiếu mọi số liệu trong báo cáo với kết quả đã lưu.',
                     '- Chịu trách nhiệm về toàn bộ nội dung báo cáo.'])
# độ rộng cột 3,0 / 6,3 / 6,7 cm
tw = [int(c / 2.54 * 1440) for c in (3.0, 6.3, 6.7)]
for gc, w in zip(tbl.find(W + 'tblGrid').findall(W + 'gridCol'), tw):
    gc.set(qn('w:w'), str(w))
for tr in tbl.findall(W + 'tr'):
    for tc, w in zip(tr.findall(W + 'tc'), tw):
        tcw = tc.find(W + 'tcPr/' + W + 'tcW')
        if tcw is not None:
            tcw.set(qn('w:w'), str(w)); tcw.set(qn('w:type'), 'dxa')
pp = subB.find(W + 'pPr')                # Phụ lục B bắt đầu trang mới
pp.insert(1, pp.makeelement(W + 'pageBreakBefore', {}))
for el in (introB, capB):                # câu dẫn và tên bảng liền với bảng
    pp = el.find(W + 'pPr')
    if pp.find(W + 'keepNext') is None:
        pp.insert(1, pp.makeelement(W + 'keepNext', {}))
anchor = plA_tbl
for el in (subB, introB, capB, tbl):
    anchor.addnext(el); anchor = el

# 4. thay ảnh Hình 2.1, 2.2 bằng bản draw.io
def replace_image(prefix, png):
    cap = [p for p in body.iter(W + 'p') if ptext(p).startswith(prefix) and sty(p) == 'HinhAnh'][0]
    ip = cap.getprevious()
    blip = list(ip.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}blip'))[0]
    D.part.related_parts[blip.get(qn('r:embed'))]._blob = open(png, 'rb').read()
    w, h = Image.open(png).size
    for tag in ('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent',
                '{http://schemas.openxmlformats.org/drawingml/2006/main}ext'):
        for ext in ip.iter(tag):
            if ext.get('cx'):
                ext.set('cy', str(int(int(ext.get('cx')) * h / w)))
hb = root / 'docs/hinh_bao_cao'
replace_image('Hình 2.1:', hb / 'minh_hoa_knn_drawio.png')
replace_image('Hình 2.2:', hb / 'quy_trinh_tong_the_drawio.png')

D.save(out)
left = [k for k in ('08/11/2026', '19/12/2020', '23/11/2026', 'Ngày nhóm tải', 'Công cụ AI hỗ trợ soạn')
        if any(k in (t.text or '') for t in body.iter(W + 't'))]
print('còn:', left, '| saved', out)
