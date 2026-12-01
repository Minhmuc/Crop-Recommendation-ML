"""Thay ảnh Hình 3.8, 3.9, 3.10 bằng bản vẽ lại thang % (giữ chiều rộng hiện có, cập nhật chiều cao theo tỷ lệ ảnh mới)."""
import sys
import docx
from docx.oxml.ns import qn
from PIL import Image
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
WP = '{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}'
H = 'D:/Crop-Recommendation-ML/docs/hinh_bao_cao/'
MAP = {'Hình 3.8:': H + 'knn_factors_A_pt.png', 'Hình 3.9:': H + 'lc_ab.png', 'Hình 3.10:': H + 'so_sanh_bon_mo_hinh_pt.png'}
txt = lambda el: ''.join(x.text or '' for x in el.iter(W + 't'))

def run(D):
    done = []
    for p in D.element.body.iter(W + 'p'):
        t = txt(p)
        key = next((k for k in MAP if t.startswith(k)), None)
        if not key or p.getprevious() is None or not list(p.getprevious().iter(A + 'blip')):
            continue
        ip = p.getprevious()
        blip = list(ip.iter(A + 'blip'))[0]
        D.part.related_parts[blip.get(qn('r:embed'))]._blob = open(MAP[key], 'rb').read()
        w, h = Image.open(MAP[key]).size
        for e in list(ip.iter(WP + 'extent')) + list(ip.iter(A + 'ext')):
            if e.get('cx'):
                e.set('cy', str(int(int(e.get('cx')) * h / w)))
        done.append(key)
    return done

if __name__ == '__main__':
    D = docx.Document(sys.argv[1]); print(run(D)); D.save(sys.argv[2])
