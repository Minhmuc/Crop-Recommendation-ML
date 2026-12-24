"""Hàm dùng chung để dựng nhom08ML.docx từ khung n_b.docx (không sửa bản gốc)."""
import re,json
from copy import deepcopy
import pandas as pd
from docx import Document
from docx.shared import Cm,Emu
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
G='D:/Crop-Recommendation-ML/'; H=G+'docs/hinh_bao_cao/nhom08ML/'
d=Document(G+'backups/lan_10_sua_c23/nhom08ML.docx'); body=d.element.body
P=[e for e in body if e.tag==qn('w:p')]; T=[e for e in body if e.tag==qn('w:tbl')]
tx=lambda e:''.join(t.text or '' for t in e.iter(qn('w:t')))
vn=lambda v,n=2:f'{float(v):.{n}f}'.replace('.',',').replace('-','−')
ng=lambda v:f'{int(v):,}'.replace(',','.')
R=lambda b,f:pd.read_csv(f'{G}outputs/crop_{b}_09/{f}.csv')
def thay(e,old,new,n=None):
    """Thay chuỗi trong một phần tử, giữ định dạng run."""
    k=0
    while old in tx(e) and (n is None or k<n):
        a=tx(e).index(old); z=a+len(old); pos=0; done=False
        for t in e.iter(qn('w:t')):
            o=t.text or ''; q=pos+len(o)
            if q>a and pos<z: t.text=o[:max(a-pos,0)]+('' if done else new)+o[max(z-pos,0):]; done=True; t.set(qn('xml:space'),'preserve')
            pos=q
        k+=1
        if old in new: break
    assert k,(old,tx(e)[:80]); return k
def datchu(e,new):
    A=[r for r in e.iter(qn('w:r')) if r.find(qn('w:t')) is not None]
    if A: r0=A[0]
    else: r0=OxmlElement('w:r'); e.append(r0)
    for r in list(e.iter(qn('w:r'))):
        if r is not r0: r.getparent().remove(r)
    for c in list(r0):
        if c.tag!=qn('w:rPr'): r0.remove(c)
    for k,ph in enumerate(re.sub(r'(Ban đầu|Điều chỉnh)-(\d)','\\1\u2011\\2',new).split('\u2011')):
        if k: r0.append(OxmlElement('w:noBreakHyphen'))
        t=OxmlElement('w:t'); t.text=ph; t.set(qn('xml:space'),'preserve'); r0.append(t)
def sao(e):
    c=deepcopy(e)
    for x in list(c.iter(qn('w:bookmarkStart'),qn('w:bookmarkEnd'))): x.getparent().remove(x)
    for x in c.iter():
        for a in list(x.attrib):
            if a.endswith('}paraId') or a.endswith('}textId'): del x.attrib[a]
    return c
def W(i,dau,*moi):
    e=P[i]; assert tx(e).startswith(dau),(i,dau,tx(e)[:60]); assert not list(e.iter(qn('w:drawing'))) and not [x for x in e.iter() if x.tag.endswith('}oMath')]
    cuoi=e
    for k,m in enumerate(moi):
        if k: c=sao(e); cuoi.addnext(c); cuoi=c
        datchu(cuoi,m)
    return cuoi
def xoa(i,dau): assert tx(P[i]).startswith(dau),(i,tx(P[i])[:50]); body.remove(P[i])
def sau(e,mau,chu):
    """Thêm sau e một đoạn cùng kiểu với đoạn mẫu."""
    c=sao(mau); datchu(c,chu); e.addnext(c); return c
cells=lambda r:r.findall(qn('w:tc'))
def setc(c,new,mau=None):
    ps=c.findall(qn('w:p')); new=new if isinstance(new,list) else [new]
    for p in ps[1:]: c.remove(p)
    p=ps[0]
    for k,m in enumerate(new):
        if k: q=sao(ps[0]); p.addnext(q); p=q
        datchu(p,m)
def rong(t,w):
    g=t.find(qn('w:tblGrid')); [g.remove(x) for x in list(g)]
    for v in w: x=OxmlElement('w:gridCol'); x.set(qn('w:w'),str(v)); g.append(x)
    for r in t.findall(qn('w:tr')):
        c=cells(r)
        while len(c)<len(w): n=deepcopy(c[-1]); c[-1].addnext(n); c.append(n)
        for x in c[len(w):]: r.remove(x)
        for x,v in zip(c,w):
            pr=x.find(qn('w:tcPr')); y=pr.find(qn('w:tcW')); y.set(qn('w:w'),str(v)); y.set(qn('w:type'),'dxa')
def bang(t,data,dau=None,gop=(),w=None,dam=()):
    """Ghi lại thân bảng từ data; gop: cột gộp ô bằng nhau; dam: chỉ số hàng in đậm."""
    if w: rong(t,w)
    r=t.findall(qn('w:tr'))
    if dau: [setc(c,v) for c,v in zip(cells(r[0]),dau)]
    mau=deepcopy(r[1])
    for c in cells(mau):
        for x in list(c.iter(qn('w:vMerge'))): x.getparent().remove(x)
    [t.remove(x) for x in r[1:]]
    for i,v in enumerate(data):
        q=sao(mau); assert len(cells(q))==len(v),(len(cells(q)),v)
        for j,(c,m) in enumerate(zip(cells(q),v)):
            if j in gop:
                tr=i>0 and data[i-1][j]==m and all(data[i-1][z]==v[z] for z in gop if z<j); s=i+1<len(data) and data[i+1][j]==m and all(data[i+1][z]==v[z] for z in gop if z<j)
                if tr or s:
                    k=OxmlElement('w:vMerge'); pr=c.find(qn('w:tcPr'))
                    if not tr: k.set(qn('w:val'),'restart')
                    y=pr.find(qn('w:vAlign')); y.addprevious(k) if y is not None else pr.append(k)
                    if tr: setc(c,''); continue
            setc(c,m)
            if i in dam:
                for z in c.iter(qn('w:r')):
                    pr=z.find(qn('w:rPr'))
                    if pr is not None and pr.find(qn('w:b')) is None:
                        b=OxmlElement('w:b'); f=pr.find(qn('w:rFonts')); f.addnext(b) if f is not None else pr.insert(0,b)
        t.append(q)
    # giữ bảng ngắn liền trang: mọi hàng trừ hàng cuối đi cùng hàng sau
    R_=t.findall(qn('w:tr'))
    for i,q in enumerate(R_):
        for p in q.iter(qn('w:p')):
            pr=p.find(qn('w:pPr')); k=pr.find(qn('w:keepNext')) if pr is not None else None
            if pr is None: continue
            giu=i<len(R_)-1 and len(R_)<=15 or i==0
            if giu and k is None:
                k=OxmlElement('w:keepNext'); y=pr.find(qn('w:pStyle')); y.addnext(k) if y is not None else pr.insert(0,k)
            if not giu and k is not None: pr.remove(k)
def anh(e,tep,cm):
    """Đổi ảnh trong đoạn e, đặt chiều rộng theo cm."""
    rid,im=d.part.get_or_add_image(tep); w=int(Cm(cm)); h=int(w*im.px_height/im.px_width)
    b=next(e.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}blip')); b.set(qn('r:embed'),rid)
    for x in e.iter():
        if x.tag.endswith('}extent') or x.tag.endswith('}ext') and x.get('cx'): x.set('cx',str(w)); x.set('cy',str(h))
        if x.tag.endswith('}srcRect'): [x.attrib.pop(a) for a in list(x.attrib)]
def hinhmoi(e,tep,cm,ten,ma=391,mc=392):
    """Chèn ảnh và tên hình sau e."""
    a=sao(P[ma]); anh(a,tep,cm); e.addnext(a); return sau(a,P[mc],ten)
def bangmoi(e,ten,mau,mc=384):
    """Chèn tên bảng và bản sao bảng mẫu sau e; trả về bảng."""
    c=sau(e,P[mc],ten); t=sao(mau); c.addnext(t); return t
