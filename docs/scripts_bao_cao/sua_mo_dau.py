"""Thay phần MỞ ĐẦU bằng bản văn xuôi 6 đoạn (phương án A, người dùng chọn 01/12/2026)."""
import copy, shutil, sys
from pathlib import Path
import docx
from docx.oxml.ns import qn

sys.stdout.reconfigure(encoding='utf8')
root = Path('D:/Crop-Recommendation-ML')
bak = root / 'backups/nhom08m_truoc_mo_dau_24.docx'
if not bak.exists():
    shutil.copy2(root / 'nhom08m.docx', bak)
out = Path(sys.argv[1])
D = docx.Document(bak)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
XS = '{http://www.w3.org/XML/1998/namespace}space'
sty = lambda p: (p.find(W + 'pPr/' + W + 'pStyle').get(qn('w:val')) if p.find(W + 'pPr/' + W + 'pStyle') is not None else '')
ptext = lambda el: ''.join(t.text or '' for t in el.iter(W + 't'))

DOAN = [
    'Lựa chọn loại cây trồng phù hợp với điều kiện đất và khí hậu là một bước cần cân nhắc khi lập kế hoạch canh tác. '
    'Các chỉ số như hàm lượng nitơ, phospho, kali, pH của đất, nhiệt độ, độ ẩm và lượng mưa mô tả trực tiếp điều kiện đó. '
    'Khi có dữ liệu gồm các chỉ số này và loại cây tương ứng, việc gợi ý cây trồng được phát biểu thành bài toán phân loại '
    'có giám sát: từ bảy giá trị đầu vào, mô hình đưa ra loại cây phù hợp.',

    'Đề tài cho phép thực hành trọn vẹn quy trình học máy của học phần, từ khảo sát và làm sạch dữ liệu, chọn và đánh giá '
    'mô hình đến tối ưu và triển khai. Dữ liệu dạng bảng gồm bảy đặc trưng số và có kích thước vừa phải, thuận lợi để khảo '
    'sát ảnh hưởng của chuẩn hóa, độ đo khoảng cách và số láng giềng. KNN dự đoán dựa trên các mẫu gần nhất, nên mỗi khuyến '
    'nghị giải thích được bằng những bản ghi cụ thể trong tập train. Vì vậy, nhóm chọn KNN làm phương pháp chính của đề tài.',

    'Mục tiêu của đề tài là xây dựng, đánh giá và tối ưu mô hình KNN khuyến nghị cây trồng từ bảy đặc trưng đất và khí hậu, '
    'rồi sử dụng mô hình trong một ứng dụng web minh họa. Để đạt mục tiêu này, nhóm khảo sát, làm sạch và chuẩn bị hai bộ '
    'dữ liệu, kiểm soát rò rỉ dữ liệu giữa tập train và tập test; so sánh KNN với Gaussian Naive Bayes (mô hình cơ sở), '
    'Decision Tree và Random Forest trong cùng điều kiện đánh giá; tối ưu KNN qua cấu hình siêu tham số, cách chuẩn hóa và '
    'lựa chọn đặc trưng; phân tích lỗi theo lớp; cuối cùng lưu mô hình và xây dựng ứng dụng gợi ý tối đa ba loại cây kèm các '
    'láng giềng gần nhất.',

    'Đối tượng nghiên cứu là thuật toán KNN cho bài toán phân loại đa lớp trên dữ liệu dạng bảng, cùng ba mô hình đối chiếu. '
    'Dữ liệu gồm hai bộ công khai được mô tả ở mục 2.2.1: bộ A có 2.200 mẫu thuộc 22 lớp cân bằng; bộ B có 1.796 mẫu ban đầu, '
    'còn 1.693 mẫu thuộc 19 lớp sau khi loại bản ghi trùng. Hai bộ được thực nghiệm riêng và giữ hệ nhãn của từng bộ. Dữ liệu '
    'không ghi địa điểm, thời điểm đo và đơn vị của N, P, K, nên kết quả của đề tài phản ánh hiệu quả trên các bản ghi của hai '
    'bộ dữ liệu này. Ứng dụng web có vai trò minh họa cách sử dụng mô hình; điểm của mỗi gợi ý là tỷ lệ phiếu của các láng giềng.',

    'Nhóm kết hợp nghiên cứu lý thuyết với thực nghiệm. Phần lý thuyết tổng hợp kiến thức về quy trình học máy, phân tích '
    'khám phá, tiền xử lý dữ liệu, thuật toán KNN và các mô hình so sánh từ giáo trình học phần, tài liệu scikit-learn và các '
    'bài báo liên quan. Phần thực nghiệm chia dữ liệu thành tập train và tập test theo tỷ lệ khoảng 80/20, theo nhóm và phân '
    'tầng theo nhãn với seed 42; tạo năm fold kiểm định chéo dùng chung cho mọi mô hình; đặt các bước biến đổi thang đo trong '
    'chuỗi xử lý để fit riêng ở từng fold; dùng tìm kiếm lưới để chọn cấu hình theo F1 macro trước khi đánh giá trên tập test. '
    'Mô hình được đánh giá bằng Accuracy, F1 macro, ma trận nhầm lẫn và phân tích lỗi theo lớp; kiểm định McNemar được dùng để '
    'so sánh hai mô hình trên cùng tập test. Thực nghiệm được cài đặt bằng Python và scikit-learn, ứng dụng minh họa được xây '
    'dựng bằng Streamlit.',

    'Ngoài phần Mở đầu và Kết luận, báo cáo gồm ba chương. Chương 1 trình bày cơ sở lý thuyết học máy. Chương 2 mô tả bài '
    'toán, dữ liệu, các thuật toán và quy trình huấn luyện. Chương 3 trình bày thực nghiệm, kết quả đánh giá trên hai bộ dữ '
    'liệu, phân tích lỗi, việc tối ưu mô hình KNN và chương trình minh họa.',
]

body = D.element.body
head = [p for p in body.iter(W + 'p') if ptext(p).strip() == 'MỞ ĐẦU' and sty(p).startswith('Heading')]
assert len(head) == 1
old = []
el = head[0].getnext()
while el is not None and not (el.tag == W + 'p' and sty(el).startswith('Heading')):
    if el.tag == W + 'p' and ptext(el).strip():
        old.append(el)
    el = el.getnext()
assert 3 <= len(old) <= 6, len(old)
print('đoạn cũ:', len(old)); [print('  -', ptext(p)[:70]) for p in old]
tpl = old[0]
anchor = old[-1]
for txt in DOAN:
    n = copy.deepcopy(tpl)
    ts = list(n.iter(W + 't')); ts[0].text = txt; ts[0].set(XS, 'preserve')
    for t in ts[1:]:
        t.getparent().remove(t)
    anchor.addnext(n); anchor = n
# giữ ngắt section (sectPr) của đoạn cũ: chuyển sang đoạn mới cuối cùng
sect = [s for p in old for s in p.iter(W + 'sectPr')]
for p in old:
    p.getparent().remove(p)
if sect:
    pPr = anchor.find(W + 'pPr')
    if pPr is None:
        pPr = anchor.makeelement(W + 'pPr', {}); anchor.insert(0, pPr)
    pPr.append(sect[-1])
    print('đã chuyển ngắt section sang đoạn cuối Mở đầu')
D.save(out)
print('saved', out)
