"""Vẽ hình bổ sung từ dữ liệu đã lưu (không huấn luyện lại):
- lc_ab.png: learning curve của KNN tối ưu trên A và B (hai khung).
- features_by_crop.png: phân bố 7 đặc trưng theo 22 loại cây trên tập train A.
Chạy: .venv/Scripts/python.exe ve_hinh_bo_sung.py <thư mục đầu ra>"""
import json, sys
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

plt.rcParams['font.family'] = 'Times New Roman'
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
R = Path('D:/Crop-Recommendation-ML/outputs')
vn = lambda v, d=2: f'{v:.{d}f}'.replace('.', ',')

# ---------- learning curve A | B ----------
fig, axes = plt.subplots(1, 2, figsize=(6.3, 3.1), dpi=300, sharey=True)
for ax, (bo, ten) in zip(axes, (('crop_a_02', 'Bộ A'), ('crop_b_02', 'Bộ B'))):
    lc = pd.read_csv(R / bo / 'knn_learning_curve.csv')
    for col, lab, c, mk in (('train', 'Phần train', '#2f5d8a', 'o'), ('validation', 'Phần kiểm định', '#d0742c', 's')):
        ax.plot(lc['so_mau'], lc[col] * 100, marker=mk, markersize=4.5, color=c, linewidth=1.2, label=lab)
        ax.fill_between(lc['so_mau'], (lc[col] - lc[col + '_sd']) * 100, ((lc[col] + lc[col + '_sd']).clip(upper=1.0)) * 100,
                        color=c, alpha=0.15, linewidth=0)
    ax.set_title(ten, fontsize=12)
    ax.set_xticks(lc['so_mau'])
    ax.set_xticklabels([f'{v:,}'.replace(',', '.') for v in lc['so_mau']], fontsize=10)
    ax.set_xlabel('Số mẫu train trong mỗi fold', fontsize=11)
    ax.grid(alpha=0.3)
    for sp in ('top', 'right'):
        ax.spines[sp].set_visible(False)
axes[0].set_ylabel('F1 macro (%)', fontsize=11)
axes[0].set_ylim(78, 101)
axes[0].yaxis.set_major_formatter(FuncFormatter(lambda v, _: vn(v, 0)))
axes[0].tick_params(axis='y', labelsize=10)
axes[1].legend(fontsize=10, loc='lower right', frameon=False)
fig.tight_layout(); fig.savefig(OUT / 'lc_ab.png', bbox_inches='tight'); plt.close(fig)

# ---------- 7 đặc trưng theo cây, tập train A ----------
d = pd.read_csv(R / 'crop_a_02' / 'dataset_used.csv')
tr = json.load(open(R / 'crop_a_02' / 'split.json'))['train_sample_ids']
d = d.iloc[tr]
order = sorted(d['label'].unique())
cols = [('N', 'N'), ('P', 'P'), ('K', 'K'), ('temperature', 'Nhiệt độ (°C)'), ('humidity', 'Độ ẩm (%)'),
        ('ph', 'pH'), ('rainfall', 'Lượng mưa (mm)')]
fig, axes = plt.subplots(4, 2, figsize=(6.3, 8.4), dpi=300)
axes = axes.ravel()
for ax, (c, ten) in zip(axes, cols):
    data = [d.loc[d['label'] == k, c].values for k in order]
    ax.boxplot(data, widths=0.6, patch_artist=True, showfliers=True,
               boxprops=dict(facecolor='#c9d6e3', edgecolor='#3b4a58', linewidth=0.6),
               medianprops=dict(color='#d0742c', linewidth=1.0),
               whiskerprops=dict(linewidth=0.6), capprops=dict(linewidth=0.6),
               flierprops=dict(marker='.', markersize=2, markeredgecolor='#555555'))
    ax.set_title(ten, fontsize=11)
    ax.set_xticks(range(1, len(order) + 1))
    ax.set_xticklabels(order, rotation=90, fontsize=8)
    ax.tick_params(axis='y', labelsize=9)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:g}'.replace('.', ',')))
    ax.grid(axis='y', alpha=0.3)
    for sp in ('top', 'right'):
        ax.spines[sp].set_visible(False)
axes[-1].axis('off')
fig.tight_layout(h_pad=0.8); fig.savefig(OUT / 'features_by_crop.png', bbox_inches='tight'); plt.close(fig)
print('saved', OUT, len(d), 'mẫu train A')
