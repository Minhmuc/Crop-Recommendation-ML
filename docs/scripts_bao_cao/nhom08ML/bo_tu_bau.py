"""F1 macro trên phần train của KNN khi mỗi mẫu không được bỏ phiếu cho chính nó, trên đúng năm fold đã lưu."""
import json,numpy as np,pandas as pd
from sklearn.neighbors import KNeighborsClassifier as KN; from sklearn.preprocessing import MinMaxScaler,StandardScaler; from sklearn.metrics import f1_score
F=['N','P','K','temperature','humidity','ph','rainfall']; out=[]
for b in 'ab':
    D=f'outputs/crop_{b}_09/'; x=pd.read_csv(D+'dataset_used.csv'); s=json.load(open(D+'split.json',encoding='utf-8')); C=np.array(sorted(x.label.unique()))
    for ten,k,sc,me in (('ban_dau',5,StandardScaler,'euclidean'),('cao_nhat',5,MinMaxScaler,'manhattan'),('duoc_chon',15,MinMaxScaler,'manhattan')):
        r=[]
        for v in s['cv_validation_sample_ids']:
            v=v if isinstance(v,list) else s['cv_validation_sample_ids'][v]; a=[i for i in s['train_sample_ids'] if i not in set(v)]
            A,V=x.loc[a],x.loc[v]; S=sc().fit(A[F]); Z=S.transform(A[F]); m=KN(k,metric=me).fit(Z,A.label); Y=np.searchsorted(C,A.label)[m.kneighbors(return_distance=False)]
            loo=C[[np.bincount(q,minlength=len(C)).argmax() for q in Y]]; r.append([f1_score(A.label,m.predict(Z),average='macro'),f1_score(A.label,loo,average='macro'),f1_score(V.label,m.predict(S.transform(V[F])),average='macro')])
        out.append([b,ten,*np.mean(r,0)])
o=pd.DataFrame(out,columns=['bo','cau_hinh','train','train_bo_tu_bau','cv']); o.to_csv('backups/lan_09/bao_cao/bo_tu_bau.csv',index=False); print(o.to_string())
a=pd.read_csv('outputs/crop_a_09/KNN_cv_raw.csv'); q=pd.read_csv('outputs/crop_b_09/KNN_cv_raw.csv'); u=pd.read_csv('outputs/crop_a_09/KNN_cau_hinh_chung.csv'); i=u[u.duoc_xet].cv_f1_trung_binh.idxmax(); c=[f'split{f}_test_f1_macro' for f in range(5)]
g=[(a.loc[a.index[a.mean_test_f1_macro.sub(u.cv_f1_A[i]).abs()<1e-12][0],k]+q.loc[q.index[q.mean_test_f1_macro.sub(u.cv_f1_B[i]).abs()<1e-12][0],k])/2 for k in c]; print('SE tb',np.std(g,ddof=1)/5**.5*100,np.std(g)/5**.5*100,'SE rieng gop',((u.cv_sd_A[i]**2+u.cv_sd_B[i]**2)**.5/2/5**.5*100))
