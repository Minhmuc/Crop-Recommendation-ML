import pymupdf,sys
from PIL import Image
S=sys.argv[1]; d=pymupdf.open('backups/lan_10_sua_c23/ml_b.pdf'); z=lambda i:d[i].get_text().strip()
a=next(i for i in range(13,d.page_count) if 'CHƯƠNG 2. PH' in z(i)[:40]); b=next(i for i in range(a,d.page_count) if 'KẾT LUẬN' in z(i)[:12]); L=[]
for i in range(a,b):
    p=d[i]; m=max([x[3] for x in p.get_text('blocks') if x[4].strip() and not x[4].strip().isdigit()]+[k['bbox'][3] for k in p.get_image_info()]); tr=(p.rect.height-56.7-m)/28.35
    if tr>4: print('trang in',i-10,'trống %.1f cm'%tr,'| trang sau:',z(i+1)[:60].replace('\n',' '))
    q=p.get_pixmap(dpi=64); L.append(Image.frombytes('RGB',(q.width,q.height),q.samples))
print('Chuong 2-3: trang in',a-10,'-',b-11)
for k in range(0,len(L),10):
    g=L[k:k+10]; w,h=g[0].size; s=Image.new('RGB',(5*(w+6),2*(h+6)),'#777')
    for j,m in enumerate(g): s.paste(m,(j%5*(w+6),j//5*(h+6)))
    s.save(f'{S}/to{k//10+1}.png')
