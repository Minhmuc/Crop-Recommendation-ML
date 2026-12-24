import sys,re; from docx import Document; from docx.oxml.ns import qn; from PIL import Image,ImageDraw; import pypdfium2 as pdf,pathlib
W=pathlib.Path(__file__).parent; n=sys.argv[1]; d=Document(W/f'{n}.docx'); a=pdf.PdfDocument(str(W/f'{n}.pdf')); T=[p.get_textpage().get_text_bounded() for p in a]; (W/f'{n}_trang.txt').write_text('\f'.join(T),'utf8')
z=lambda t:''.join(x for x in t.casefold() if x.isalnum()); cut=next(i for i,t in enumerate(T) if 'chương1cơsởlýthuyết' in z(t)[:40]); print('trang PDF',len(T),'Chuong 1 o',cut+1)
def so(i): return T[i].strip().split('\n')[0].strip(), T[i].strip().split('\n')[-1].strip()
sai=[];k=0
for e in d.element.body.iter(qn('w:p')):
    if 'PAGEREF' not in ''.join(t.text or '' for t in e.iter(qn('w:instrText'))): continue
    t=[x.text or '' for x in e.iter(qn('w:t'))]; k+=1
    if t and t[-1].isdigit():
        i=int(t[-1])+cut-1
        if i>=len(T) or z(''.join(t[:-1])) not in z(T[i]): sai.append((''.join(t)[:70]))
print('muc luc',k,'sai',sai); print('loi truong',re.findall('Error!|Lỗi!',' '.join(T))); print('trang ngan',[(i+1,len(t.strip())) for i,t in enumerate(T) if len(t.strip())<450])
for e in d.element.body.iter(qn('w:p')):
    s=''.join(x.text or '' for x in e.iter(qn('w:t')))
    if re.match('KẾT LUẬN|TÀI LIỆU THAM|PHỤ LỤC|CHƯƠNG 3',s) and s[-1].isdigit(): print(s)
if 'anh' in sys.argv:
    o=W/n; o.mkdir(exist_ok=True)
    for f in range(0,len(T),12):
        s=Image.new('RGB',(6*330,2*468),'#ccc')
        for j in range(f,min(f+12,len(T))):
            m=a[j].render(scale=1.6).to_pil().convert('RGB'); m.save(o/f'{j+1}.png'); m=m.resize((326,int(326*m.height/m.width))); q=((j-f)%6*330,(j-f)//6*468); s.paste(m,q); ImageDraw.Draw(s).text((q[0]+4,q[1]+2),str(j+1),fill='red')
        s.save(o/f'to_{f//12+1}.png')
