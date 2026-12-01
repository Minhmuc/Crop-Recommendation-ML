"""Vẽ lại Hình 3.2, 3.3 (histogram) và 3.4 (tương quan Pearson) trên tập train A:
dấu phẩy thập phân, nhãn tiếng Việt, chữ đủ lớn khi in A4. Dữ liệu: outputs/crop_a_02/dataset_used.csv + split.json.
Chạy: .venv/Scripts/python.exe ve_hinh_kham_pha.py <thư mục đầu ra>"""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

plt.rcParams['font.family'] = 'Times New Roman'
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
R = Path('D:/Crop-Recommendation-ML/outputs/crop_a_02')
d = pd.read_csv(R / 'dataset_used.csv').iloc[json.load(open(R / 'split.json'))['train_sample_ids']]
vn = FuncFormatter(lambda v, _: f'{v:g}'.replace('.', ','))
TEN = {'N': 'N', 'P': 'P', 'K': 'K', 'temperature': 'Nhiệt độ (°C)', 'humidity': 'Độ ẩm (%)', 'ph': 'pH', 'rainfall': 'Lượng mưa (mm)'}

def hist(cols, fname, ncol):
    fig, axes = plt.subplots(1, ncol, figsize=(6.3, 2.3), dpi=300)
    for ax, c in zip(axes, cols):
        ax.hist(d[c], bins=25, color='#5b7fb0', edgecolor='white', linewidth=0.4)
        ax.set_title(TEN[c], fontsize=10.5)
        ax.tick_params(labelsize=8.5)
        ax.xaxis.set_major_formatter(vn); ax.grid(axis='y', alpha=0.3)
        for sp in ('top', 'right'):
            ax.spines[sp].set_visible(False)
    axes[0].set_ylabel('Số mẫu', fontsize=9.5)
    fig.tight_layout(w_pad=0.6); fig.savefig(OUT / fname, bbox_inches='tight'); plt.close(fig)

hist(['N', 'P', 'K', 'temperature'], 'hist_npk_nhietdo_A.png', 4)
hist(['humidity', 'ph', 'rainfall'], 'hist_doam_ph_mua_A.png', 3)

cols = list(TEN)
cm = d[cols].corr(method='pearson').values
fig, ax = plt.subplots(figsize=(5.6, 4.6), dpi=300)
im = ax.imshow(cm, cmap='coolwarm', vmin=-1, vmax=1)
ax.set_xticks(range(7)); ax.set_yticks(range(7))
lab = [TEN[c] for c in cols]
ax.set_xticklabels(lab, rotation=35, ha='right', fontsize=9.5); ax.set_yticklabels(lab, fontsize=9.5)
for i in range(7):
    for j in range(7):
        ax.text(j, i, f'{cm[i, j]:.2f}'.replace('.', ','), ha='center', va='center', fontsize=9,
                color='white' if abs(cm[i, j]) > 0.6 else 'black')
cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04); cb.ax.tick_params(labelsize=8.5)
cb.ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:.1f}'.replace('.', ',')))
fig.tight_layout(); fig.savefig(OUT / 'tuong_quan_A.png', bbox_inches='tight'); plt.close(fig)
sys.stdout.reconfigure(encoding='utf8')
print('P–K', round(cm[1, 2], 3), '| n =', len(d))
