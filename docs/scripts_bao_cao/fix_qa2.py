"""Sửa đợt 2 theo QA Opus: chặn in + nên sửa + một phần tùy chọn."""
import re, shutil, sys
from pathlib import Path
import docx
from docx.oxml.ns import qn
from PIL import Image

sys.stdout.reconfigure(encoding='utf8')
HERE = Path(__file__).parent
root = Path('D:/Crop-Recommendation-ML')
src = root / 'nhom08m.docx'
bak = root / 'backups/nhom08m_truoc_qa2_18.docx'
out = Path(sys.argv[1])
if not bak.exists():
    shutil.copy2(src, bak)
D = docx.Document(bak)          # luôn chạy lại từ bản sao lưu để tránh áp hai lần
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
XS = '{http://www.w3.org/XML/1998/namespace}space'
body = D.element.body
ptext = lambda el: ''.join(t.text or '' for t in el.iter(W + 't'))

def replace_in(el, old, new):
    ts = [t for t in el.iter(W + 't') if t.text]
    full = ''.join(t.text for t in ts)
    a = full.index(old); b = a + len(old); pos = 0; first = True
    for t in ts:
        s, e = pos, pos + len(t.text); pos = e
        if e <= a or s >= b:
            continue
        lo, hi = max(a, s) - s, min(b, e) - s
        t.text = (t.text[:lo] + new + t.text[hi:]) if first else (t.text[:lo] + t.text[hi:])
        first = False; t.set(XS, 'preserve')

def fix(old, new, count=1):
    def sty(p):
        s = p.find(W + 'pPr/' + W + 'pStyle'); return s.get(qn('w:val')).lower() if s is not None else ''
    hits = [p for p in body.iter(W + 'p') if old in ptext(p) and 'toc' not in sty(p)]
    assert len(hits) == count, (old, len(hits))
    for p in hits:
        replace_in(p, old, new)

# --- chặn in + nên sửa ---
fix('Gói mô hình KNN tối ưu của từng bộ (Bảng 3.18)', 'Gói mô hình KNN tối ưu của từng bộ (Bảng 3.19)')
fix(', seed 42, tính toán chạy một luồng (n_jobs=1).', ', seed 42; mọi phép tính chạy trên một luồng xử lý.')
fix('cách chia phân tầng theo nhóm (StratifiedGroupKFold)', 'cách chia theo nhóm, phân tầng theo nhãn (StratifiedGroupKFold)')
fix('Chia train/test phân tầng theo nhóm, seed 42', 'Chia train/test theo nhóm, phân tầng theo nhãn, seed 42')
fix('chia train/test theo nhóm đầu vào, kiểm định chéo năm fold phân tầng theo nhóm, tiền xử lý đặt trong chuỗi xử lý và seed 42.',
    'chia train/test và năm fold kiểm định chéo theo nhóm đầu vào, phân tầng theo nhãn, tiền xử lý đặt trong chuỗi xử lý, seed 42.')
# KẾT LUẬN giữ vừa một trang: đoạn khai báo AI gọn lại, giữ đủ ý
fix('Công cụ AI được sử dụng để hỗ trợ soạn và rà soát mã notebook và ứng dụng minh họa, gợi ý cách trình bày,',
    'Công cụ AI hỗ trợ soạn và rà soát mã notebook, ứng dụng minh họa, gợi ý cách trình bày,')
fix('Số liệu trong báo cáo được đối chiếu với kết quả đã lưu; riêng kiểm định McNemar, η² và độ nhọn dư được tính bổ sung từ kết quả đã lưu bằng một đoạn mã riêng, ngoài notebook.',
    'Số liệu được đối chiếu với kết quả đã lưu; riêng McNemar, η² và độ nhọn dư được tính bổ sung từ kết quả này bằng mã riêng ngoài notebook.')
fix('trong đó độ lệch chuẩn chia cho số fold,', 'trong đó độ lệch chuẩn được tính với mẫu số bằng số fold,')
fix('thí nghiệm bỏ lần lượt từng thay đổi', 'thí nghiệm tách riêng tác động của từng thay đổi', count=2)
fix('Cách cài thư viện và lệnh khởi chạy ứng dụng được ghi ở Phụ lục.',
    'Lệnh cài thư viện và lệnh khởi chạy ứng dụng được ghi ở Phụ lục (Bảng PL.1).')
fix('Danh sách thư viện và phiên bản cần cài trước khi chạy notebook và ứng dụng',
    'Danh sách thư viện và phiên bản; cài bằng lệnh pip install -r requirements.txt trước khi chạy notebook và ứng dụng')
# --- tùy chọn ---
fix('Kiểm định thống kê mới thực hiện cho một số cặp mô hình trên tập test; so sánh theo fold chỉ mang tính mô tả; kết quả chưa được lặp với nhiều seed.',
    'Kiểm định thống kê mới thực hiện cho một số cặp mô hình trên tập test, còn so sánh theo fold chỉ mang tính mô tả. Kết quả chưa được lặp với nhiều seed.')

def table_by_header(h0):
    ts = [t for t in body.iter(W + 'tbl') if ptext(t.find(W + 'tr')).startswith(h0)]
    assert len(ts) == 1, h0; return ts[0]

def set_cell(tc, text):
    ps = tc.findall(W + 'p')
    for p in ps[1:]:
        tc.remove(p)
    ts = list(ps[0].iter(W + 't')); ts[0].text = text; ts[0].set(XS, 'preserve')
    for t in ts[1:]:
        t.getparent().remove(t)

# Bảng 3.10 gọn lại
t310 = table_by_header('Tên gọi')
rows = t310.findall(W + 'tr')
cell = lambda r, c: rows[r].findall(W + 'tc')[c]
set_cell(cell(1, 2), 'StandardScaler, k = 5, Euclidean, uniform (đồng đều)')
set_cell(cell(2, 2), 'Cao nhất trong 162 cấu hình (mục 3.4.2). A: thang gốc, k = 3, Manhattan, distance; '
                     'B: MinMaxScaler, k = 5, Euclidean, uniform')
for r in (3, 4):
    set_cell(cell(r, 1), '5 đặc trưng có MI cao nhất, chọn lại ở từng fold (mục 3.4.3)')

# Bảng 3.19: cột Thành phần tiếng Việt
t319 = table_by_header('Khóa')
names = {'Khóa': 'Thành phần (tên khóa)', 'schema_version': 'Phiên bản cấu trúc gói (schema_version)',
         'pipeline': 'Chuỗi xử lý đã fit (pipeline)', 'features': 'Danh sách đặc trưng (features)',
         'classes': 'Danh sách nhãn (classes)', 'training_bounds': 'Khoảng giá trị trên tập train (training_bounds)',
         'config, selection, versions': 'Cấu hình, kết quả lựa chọn, phiên bản (config, selection, versions)'}
for tr in t319.findall(W + 'tr'):
    tc = tr.findall(W + 'tc')[0]
    set_cell(tc, names[ptext(tc).strip()])

# Bảng 2.4: bỏ dòng số luồng
t24 = table_by_header('Tham số hoặc bước')
for tr in t24.findall(W + 'tr'):
    if ptext(tr).startswith('Số luồng tính toán'):
        t24.remove(tr)

# "KNN tối ưu" lần đầu trong thân bài (trước Bảng 3.10) → thêm dẫn chiếu
started = False
for p in body.iter(W + 'p'):
    s = p.find(W + 'pPr/' + W + 'pStyle')
    if ptext(p).strip() == 'MỞ ĐẦU' and s is not None and s.get(qn('w:val')) == 'Heading1':
        started = True; continue
    if started and 'KNN tối ưu' in ptext(p) and s is not None and s.get(qn('w:val')) == 'NoiDung':
        replace_in(p, 'KNN tối ưu', 'KNN tối ưu (mô hình KNN sau tối ưu, xem mục 3.4)')
        print('dẫn chiếu thêm ở:', ptext(p)[:90]); break

# Gạch nối không ngắt dòng trong nhãn Ban đầu-k / Điều chỉnh-k
LAB = re.compile(r'(Ban đầu|Điều chỉnh)-(\d)')
nfix = 0
for t in list(body.iter(W + 't')):
    if not t.text or not LAB.search(t.text):
        continue
    r = t.getparent()
    parts = re.split(r'(?<=Ban đầu)-(?=\d)|(?<=Điều chỉnh)-(?=\d)', t.text)
    t.text = parts[0]; t.set(XS, 'preserve'); prev = r
    for part in parts[1:]:
        nb = docx.oxml.parse_xml(r.xml); [nb.remove(c) for c in list(nb) if c.tag != W + 'rPr']
        nb.append(nb.makeelement(W + 'noBreakHyphen', {}))
        prev.addnext(nb); prev = nb
        nr = docx.oxml.parse_xml(r.xml); [nr.remove(c) for c in list(nr) if c.tag != W + 'rPr']
        tt = nr.makeelement(W + 't', {XS: 'preserve'}); tt.text = part; nr.append(tt)
        prev.addnext(nr); prev = nr; nfix += 1
print('gạch nối không ngắt:', nfix)

# Hình 2.2: thay ảnh đã sửa chữ
cap = [p for p in body.iter(W + 'p') if ptext(p).startswith('Hình 2.2:')
       and p.find(W + 'pPr/' + W + 'pStyle') is not None and p.find(W + 'pPr/' + W + 'pStyle').get(qn('w:val')) == 'HinhAnh'][0]
ip = cap.getprevious()
blip = list(ip.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}blip'))[0]
D.part.related_parts[blip.get(qn('r:embed'))]._blob = open(HERE / 'quy_trinh.png', 'rb').read()

D.save(out)
left = [w for w in ('n_jobs', 'phân tầng theo nhóm', 'bỏ lần lượt', 'Bảng 3.18)', 'schema_version |')
        if any(w in (t.text or '') for t in body.iter(W + 't'))]
print('còn:', left, '| saved', out)
