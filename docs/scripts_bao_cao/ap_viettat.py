"""Rà bảng viết tắt (01/12/2026): sửa nghĩa TP/FP/FN, thêm viết tắt có dùng trong bài, sắp theo ABC."""
import copy, re, shutil, sys
from pathlib import Path
import docx
from docx.oxml.ns import qn
sys.stdout.reconfigure(encoding='utf8')
HERE = Path(__file__).parent; root = Path('D:/Crop-Recommendation-ML')
bak = root / 'backups/nhom08m_truoc_viet_tat3_35.docx'
if not bak.exists(): shutil.copy2(root / 'nhom08m.docx', bak)
D = docx.Document(bak)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'; XS = '{http://www.w3.org/XML/1998/namespace}space'
body = D.element.body
txt = lambda el: ''.join(x.text or '' for x in el.iter(W + 't'))
ROWS = [
 ('AI', 'Artificial Intelligence', 'Trí tuệ nhân tạo'),
 ('CV', 'Cross-Validation', 'Kiểm định chéo'),
 ('EDA', 'Exploratory Data Analysis', 'Phân tích khám phá dữ liệu'),
 ('IQR', 'Interquartile Range', 'Khoảng tứ phân vị'),
 ('KNN', 'k-Nearest Neighbors', 'k láng giềng gần nhất'),
 ('MI', 'Mutual Information', 'Thông tin tương hỗ'),
 ('NB', 'Naive Bayes', 'Bộ phân loại Bayes ngây thơ; Gaussian NB giả định mỗi đặc trưng có phân bố chuẩn trong từng lớp'),
 ('NIST', 'National Institute of Standards and Technology', 'Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ'),
 ('SD', 'Standard Deviation', 'Độ lệch chuẩn'),
]
head = [p for p in body.iter(W + 'p') if txt(p).strip() == 'DANH MỤC TỪ VIẾT TẮT'][0]
tb = head.getnext()
while tb.tag != W + 'tbl': tb = tb.getnext()
trs = tb.findall(W + 'tr'); tpl = trs[1]
for tr in trs[1:]: tb.remove(tr)
for row in ROWS:
    tr = copy.deepcopy(tpl)
    for tc, v in zip(tr.findall(W + 'tc'), row):
        ts = list(tc.iter(W + 't')); ts[0].text = v; ts[0].set(XS, 'preserve')
        for t in ts[1:]: t.text = ''
    tb.append(tr)
tw = [int(c / 2.54 * 1440) for c in (2.3, 5.4, 8.3)]
for gc, w in zip(tb.find(W + 'tblGrid').findall(W + 'gridCol'), tw): gc.set(qn('w:w'), str(w))
for tr in tb.findall(W + 'tr'):
    for tc, w in zip(tr.findall(W + 'tc'), tw):
        tcw = tc.find(W + 'tcPr/' + W + 'tcW')
        if tcw is not None: tcw.set(qn('w:w'), str(w)); tcw.set(qn('w:type'), 'dxa')
hdr = tb.findall(W + 'tr')[0].findall(W + 'tc')
for tc, v in zip(hdr, ('Từ viết tắt', 'Tên đầy đủ', 'Ý nghĩa trong báo cáo')):
    ts = list(tc.iter(W + 't')); ts[0].text = v
    for t in ts[1:]: t.text = ''
# câu định nghĩa TP/FP/FN trong mục 1.6.1
sty = lambda p: (p.find(W + 'pPr/' + W + 'pStyle').get(qn('w:val')) if p.find(W + 'pPr/' + W + 'pStyle') is not None else '')
ws = lambda s: re.sub(r'\s+', ' ', s).strip()
src = open(HERE.parent / 'dot4/apply_dot4.py', encoding='utf8').read()
exec(src.split('def paras():')[0].split('log = []')[1])
paras = [p for p in body.iter(W + 'p') if 'toc' not in sty(p).lower()]
R0 = [('số mẫu dương tính thật TP', 'TP'), ('là phần tử đường chéo của lớp c;', 'là số mẫu lớp c được dự đoán đúng, tức phần tử đường chéo của lớp c;'),
     ('số mẫu dương tính giả FP', 'FP'), ('số mẫu âm tính giả FN', 'FN')]
R = []
miss = []
for o, n in R:
    hits = [p for p in paras if o in norm_map(p)[0]]
    if len(hits) != 1 or not replace_norm(hits[0], o, n): miss.append(o)
D.save(sys.argv[1]); print('không khớp:', miss, '| số dòng:', len(ROWS))
