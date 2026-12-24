"""Hình 3.4: tương quan Pearson trên tập train A và B, vẽ từ tuong_quan_train.csv."""
import pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'Times New Roman','font.size':11,'savefig.dpi':300,'savefig.bbox':'tight'})
L=['N','P','K','Nhiệt độ','Độ ẩm','pH','Lượng mưa']; f,A=plt.subplots(1,2,figsize=(6.7,3.75),sharey=True)
for a,b in zip(A,'ab'):
    c=pd.read_csv(f'outputs/crop_{b}_09/tuong_quan_train.csv',index_col=0).values; m=a.imshow(c,vmin=-1,vmax=1,cmap='coolwarm')
    for i in range(7):
        for j in range(7): a.text(j,i,f'{c[i,j]:.2f}'.replace('.',',').replace('-','−'),ha='center',va='center',fontsize=9,color='white' if abs(c[i,j])>.7 else 'black')
    a.set_xticks(range(7),L,rotation=45,ha='right',rotation_mode='anchor'); a.set_yticks(range(7),L); a.set_title('Bộ '+b.upper(),fontsize=12); a.tick_params(length=0)
    for s in a.spines.values(): s.set_visible(False)
f.tight_layout(); k=f.colorbar(m,ax=A,fraction=.022,pad=.02); k.set_ticks([-1,-.5,0,.5,1],labels=['−1,0','−0,5','0,0','0,5','1,0']); k.ax.tick_params(labelsize=9.5); k.outline.set_visible(False)
f.savefig('docs/hinh_bao_cao/nhom08ML/tuong_quan_AB.png')
