"""Vẽ các biểu đồ của báo cáo nhom08ML từ kết quả đã lưu của lần chạy 09 (không huấn luyện lại)."""
import json,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter,FixedLocator
plt.rcParams.update({'font.family':'Times New Roman','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':300,'savefig.bbox':'tight'})
R=lambda b,f:pd.read_csv(f'outputs/crop_{b}_09/{f}.csv'); O='docs/hinh_bao_cao/nhom08ML/'; X,C='#2f5d8a','#d0742c'
vn=lambda v,d=2:f'{v:.{d}f}'.replace('.',','); ng=lambda v:f'{int(v):,}'.replace(',','.')
def trg(b): d=R(b,'dataset_used'); return d,d.loc[json.load(open(f'outputs/crop_{b}_09/split.json',encoding='utf-8'))['train_sample_ids']]
dB,tB=trg('b')
# Hình phân bố nhãn B
v=dB.label.value_counts().sort_index().sort_values(kind='stable'); f,a=plt.subplots(figsize=(6.3,4.3)); a.barh(v.index,v,color=X,height=.68)
for i,n in enumerate(v): a.text(n+12,i,ng(n),va='center',fontsize=10)
a.set_xlabel('Số mẫu trong B'); a.set_xlim(0,1330); a.xaxis.set_major_formatter(FuncFormatter(lambda x,_:ng(x))); f.savefig(O+'nhan_B.png'); plt.close(f)
# Hình hộp B
f,A=plt.subplots(2,2,figsize=(6.5,5.6)); o=sorted(tB.label.unique())
for a,(c,t) in zip(A.ravel(),(('N','N'),('P','P'),('K','K'),('rainfall','Lượng mưa (mm)'))):
    a.boxplot([tB.loc[tB.label==k,c] for k in o],widths=.62,patch_artist=True,boxprops=dict(facecolor='#c9d6e3',edgecolor='#3b4a58',linewidth=.6),medianprops=dict(color=C,linewidth=1.1),whiskerprops=dict(linewidth=.6),capprops=dict(linewidth=.6),flierprops=dict(marker='.',markersize=1.5,markeredgecolor='#777'))
    a.set_title(t,fontsize=11.5); a.set_xticks(range(1,len(o)+1)); a.set_xticklabels(o,rotation=90,fontsize=9); a.tick_params(axis='y',labelsize=9.5); a.yaxis.set_major_formatter(FuncFormatter(lambda x,_:ng(x)))
f.tight_layout(); f.savefig(O+'dac_trung_theo_cay_B.png'); plt.close(f)
# Ma trận nhầm lẫn
for b in 'ab':
    p=R(b,'test_predictions'); L=sorted(p.true_label.unique()); M=pd.crosstab(p.true_label,p.pred_KNN).reindex(index=L,columns=L,fill_value=0).values; n=len(L); s=M.sum(1,keepdims=True)
    f,a=plt.subplots(figsize=(6.1,5.9)); I=np.ones((n,n,3))
    for i in range(n):
        for j in range(n):
            if M[i,j]: r=M[i,j]/s[i,0]; I[i,j]=np.array(matplotlib.colormaps['Blues'](.15+.45*r)[:3]) if i==j else np.array(matplotlib.colormaps['Oranges'](.18+1.3*min(r,.35))[:3])
    a.imshow(I)
    for i in range(n):
        for j in range(n):
            if M[i,j]: a.text(j,i,M[i,j],ha='center',va='center',fontsize=8.5 if b=='b' else 8,weight='bold' if i!=j else 'normal')
    a.set_xticks(range(n),L,rotation=90,fontsize=9.5); a.set_yticks(range(n),L,fontsize=9.5); a.set_xticks(np.arange(-.5,n),minor=True); a.set_yticks(np.arange(-.5,n),minor=True); a.grid(which='minor',color='#d9d9d9',linewidth=.4); a.tick_params(which='both',length=0)
    for z in a.spines.values(): z.set_visible(True); z.set_linewidth(.6)
    a.set_xlabel('Nhãn dự đoán'); a.set_ylabel('Nhãn thật'); f.savefig(O+f'nham_lan_{b.upper()}.png'); plt.close(f)
# Quá khớp theo k
q=R('b','knn_qua_khop_theo_k'); f,A=plt.subplots(1,2,figsize=(6.5,3.2)); x=range(len(q))
for a,b in zip(A,'AB'):
    a.fill_between(x,100*q['cv_f1_'+b],100*q['train_f1_'+b],color='#8a8a8a',alpha=.15,linewidth=0,label='Chênh lệch'); a.plot(x,100*q['train_f1_'+b],'o-',color=X,ms=4.5,lw=1.3,label='Phần train'); a.plot(x,100*q['cv_f1_'+b],'s-',color=C,ms=4.5,lw=1.3,label='Phần kiểm định')
    i=list(q.k).index(15); a.axvline(i,color='#444',ls='--',lw=.9,label='k = 15 (được chọn)'); a.set_xticks(x,q.k); a.set_xlabel('Số láng giềng k'); a.set_title('Bộ '+b,fontsize=12); a.grid(alpha=.3); a.yaxis.set_major_formatter(FuncFormatter(lambda y,_:f'{y:g}'.replace('.',',')))
A[0].set_ylabel('F1 macro (%)'); f.tight_layout(); f.legend(*A[0].get_legend_handles_labels(),loc='upper center',bbox_to_anchor=(.5,.02),ncol=4,frameon=False,fontsize=10); f.savefig(O+'qua_khop_theo_k.png'); plt.close(f)
# Từng yếu tố
t=R('a','KNN_cau_hinh_chung'); G=dict(MinMaxScaler=lambda *a,**k:'MinMax',StandardScaler=lambda *a,**k:'Standard'); c=[eval(s,dict(G)) for s in t.cau_hinh]
t['k']=[z['knn__n_neighbors'] for z in c]; t['m']=[z['knn__metric'].capitalize()+(' p = 3' if z['knn__metric']=='minkowski' else '') for z in c]; t['w']=[z['knn__weights'] for z in c]; t['s']=[{'passthrough':'Thang gốc'}.get(z['scale'],z['scale']) for z in c]; h=t[t.duoc_chon].iloc[0]
f,A=plt.subplots(2,2,figsize=(6.5,5))
for a,(e,ti,od) in zip(A.ravel(),(('k','Số láng giềng k',None),('s','Cách biến đổi thang đo',['Thang gốc','Standard','MinMax']),('m','Độ đo khoảng cách',['Euclidean','Manhattan','Minkowski p = 3']),('w','Trọng số láng giềng',['uniform','distance']))):
    z=t[np.logical_and.reduce([t[g]==h[g] for g in 'kmws' if g!=e])].set_index(e); z=z.sort_index() if od is None else z.loc[od]
    for b,co,mk in (('A',X,'o'),('B',C,'s')): a.errorbar(range(len(z)),100*z['cv_f1_'+b],100*z['cv_sd_'+b],color=co,marker=mk,ms=4,lw=1.2,capsize=3,label='Bộ '+b)
    a.set_xticks(range(len(z)),z.index,fontsize=9.5); a.set_title(ti,fontsize=11.5); a.grid(alpha=.3); a.set_ylim(63,101); a.set_xlim(-.4,len(z)-.6)
for a in A[:,0]: a.set_ylabel('F1 macro (%)')
f.tight_layout(); f.legend(*A[0,0].get_legend_handles_labels(),loc='upper center',bbox_to_anchor=(.5,.02),ncol=2,frameon=False); f.savefig(O+'tung_yeu_to.png'); plt.close(f)
# Đường cong học tập
f,A=plt.subplots(1,2,figsize=(6.5,3.1))
for a,b in zip(A,'ab'):
    l=R(b,'knn_learning_curve')
    for e,co,mk,la in (('train',X,'o','Phần train'),('validation',C,'s','Phần kiểm định')): a.plot(l.so_mau,100*l[e],marker=mk,color=co,ms=4.5,lw=1.3,label=la); a.fill_between(l.so_mau,100*(l[e]-l[e+'_sd']),100*(l[e]+l[e+'_sd']),color=co,alpha=.15,linewidth=0)
    a.set_xticks(l.so_mau,[ng(n) for n in l.so_mau]); a.set_title('Bộ '+b.upper(),fontsize=12); a.set_xlabel('Số mẫu train trong mỗi fold'); a.grid(alpha=.3); a.yaxis.set_major_formatter(FuncFormatter(lambda y,_:f'{y:g}'.replace('.',',')))
A[0].set_ylabel('F1 macro (%)'); A[1].legend(frameon=False,loc='lower right',fontsize=10); f.tight_layout(); f.savefig(O+'duong_cong_hoc_tap.png'); plt.close(f)
# Bốn mô hình
f,A=plt.subplots(2,1,figsize=(6.5,5.2)); N=['KNN','Gaussian NB','Decision Tree','Random Forest']
for a,b,y0,y1 in zip(A,'ab',(90,60),(101,102)):
    c=R(b,'comparison').set_index('model').loc[['KNN','GaussianNB','DecisionTree','RandomForest']]; x=np.arange(4)
    for d,(e,co,la,sd) in enumerate((('train_f1_macro','#9db4cb','Phần train',None),('cv_f1_macro',X,'Kiểm định chéo (± SD)','cv_f1_sd'),('test_f1_macro','#dd9c33','Tập test',None))):
        a.bar(x+(d-1)*.27,100*c[e],.26,color=co,label=la,yerr=None if sd is None else 100*c[sd],capsize=2.5,error_kw=dict(lw=.9))
        for i,u in enumerate(100*c[e]): a.text(i+(d-1)*.27,y0+(y1-y0)*.02,vn(u),ha='center',va='bottom',fontsize=9.5,color='white' if d==1 else 'black')
    a.set_ylim(y0,y1); a.set_xticks(x,N,fontsize=10.5); a.set_title('Bộ '+b.upper(),fontsize=12)
[q.set_ylabel('F1 macro (%)') for q in A]; f.tight_layout(); f.legend(*A[0].get_legend_handles_labels(),loc='upper center',bbox_to_anchor=(.5,.02),ncol=3,frameon=False,fontsize=10); f.savefig(O+'bon_mo_hinh.png'); plt.close(f)
print('ok')
