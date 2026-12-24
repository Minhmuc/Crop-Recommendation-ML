"""Vẽ Hình 3.2 (bộ A) và 3.3 (bộ B): histogram bảy đặc trưng trên tập train lần 09, không huấn luyện lại.
Chạy từ gốc repo: .venv/Scripts/python.exe docs/scripts_bao_cao/nhom08ML/ve_phan_bo_AB.py"""
import json,pandas as pd,matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter,MaxNLocator
plt.rcParams['font.family']='Times New Roman'
TEN={'N':'N','P':'P','K':'K','temperature':'Nhiệt độ (°C)','humidity':'Độ ẩm (%)','ph':'pH','rainfall':'Lượng mưa (mm)'}
vn=FuncFormatter(lambda v,_:f'{v:,.10g}'.replace(',','_').replace('.',',').replace('_','.'))
for b in 'ab':
    r=f'outputs/crop_{b}_09/'
    d=pd.read_csv(r+'dataset_used.csv').loc[json.load(open(r+'split.json',encoding='utf-8'))['train_sample_ids']]
    f,A=plt.subplots(2,4,figsize=(6.3,2.75),dpi=300)
    for a,c in zip(A.ravel(),TEN):
        a.hist(d[c],bins=25,color='#5b7fb0',edgecolor='white',linewidth=.4)
        a.set_title(TEN[c],fontsize=10.5); a.tick_params(labelsize=8.5); a.grid(axis='y',alpha=.3)
        a.xaxis.set_major_locator(MaxNLocator(2 if (b,c)==('b','rainfall') else 4,steps=[1,2,5,10])); a.yaxis.set_major_locator(MaxNLocator(4,steps=[1,2,5,10]))
        a.xaxis.set_major_formatter(vn); a.yaxis.set_major_formatter(vn)
        for s in ('top','right'): a.spines[s].set_visible(False)
    A[1,3].set_visible(False)
    for a in A[:,0]: a.set_ylabel('Số mẫu',fontsize=9.5)
    f.tight_layout(w_pad=.6,h_pad=.6); f.savefig(f'docs/hinh_bao_cao/nhom08ML/phan_bo_{b.upper()}.png',bbox_inches='tight'); plt.close(f)
    print(b.upper(),len(d)); print(d[list(TEN)].describe().loc[['mean','50%','min','max']].round(2).to_string()); print('skew',d[list(TEN)].skew().round(2).to_dict())
    if b=='b': print('mưa <=500:',round((d.rainfall<=500).mean()*100,2),'%; >1000:',round((d.rainfall>1000).mean()*100,2),'%')
