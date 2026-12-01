"""Vẽ lại Hình 3.12 (bốn biến thể KNN trên B) và Hình 3.13 (đường cong học tập của KNN tối ưu trên B)
từ CSV đã lưu trong outputs/crop_b_02; không huấn luyện lại mô hình."""
import sys
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams['font.family'] = 'Times New Roman'
src = Path('D:/Crop-Recommendation-ML/outputs/crop_b_02')
out = Path(sys.argv[1])
vn = lambda v, d=5: f'{v:.{d}f}'.replace('.', ',')

# ---- Hình 3.12 ----
ab = pd.read_csv(src / 'knn_ablation.csv').set_index('variant')
order = [('start_7', 'Ban đầu-7\n(7 đặc trưng)'), ('tuned_7', 'Điều chỉnh-7\n(7 đặc trưng)'),
         ('start_5', 'Ban đầu-5\n(5 đặc trưng)'), ('tuned_5', 'Điều chỉnh-5\n(5 đặc trưng)')]
fig, ax = plt.subplots(figsize=(6.3, 3.1), dpi=300)
for i, (key, lab) in enumerate(order):
    m, s = ab.loc[key, 'cv_f1_macro'], ab.loc[key, 'cv_f1_sd']
    ax.bar(i, m, width=0.62, color='#2f5d8a' if key == 'tuned_7' else '#a9bccd', edgecolor='#3b4a58', linewidth=0.6)
    ax.errorbar(i, m, yerr=s, color='#222222', capsize=4, linewidth=0.9)
    ax.text(i, m + s + 0.002, vn(m), ha='center', va='bottom', fontsize=8.5)
ax.set_xticks(range(4)); ax.set_xticklabels([l for _, l in order], fontsize=8.5)
ax.set_ylim(0.90, 1.02); ax.set_ylabel('F1 macro kiểm định chéo (± SD)', fontsize=9)
ax.set_xlabel('Biến thể KNN', fontsize=9)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: vn(v, 2)))
ax.tick_params(axis='y', labelsize=8.5); ax.grid(axis='y', alpha=0.3); ax.set_axisbelow(True)
for sp in ('top', 'right'):
    ax.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig(out / 'hinh_3_12_bien_the_knn_B.png', bbox_inches='tight'); plt.close(fig)

# ---- Hình 3.13 ----
lc = pd.read_csv(src / 'knn_learning_curve.csv')
fig, ax = plt.subplots(figsize=(6.3, 3.1), dpi=300)
for col, lab, c, mk in (('train', 'Phần train', '#2f5d8a', 'o'), ('validation', 'Phần kiểm định', '#d0742c', 's')):
    ax.plot(lc['so_mau'], lc[col], marker=mk, markersize=4, color=c, linewidth=1.3, label=lab)
    ax.fill_between(lc['so_mau'], lc[col] - lc[col + '_sd'], (lc[col] + lc[col + '_sd']).clip(upper=1.0),
                    color=c, alpha=0.15, linewidth=0)
ax.set_xlabel('Số mẫu train trong mỗi fold', fontsize=9); ax.set_ylabel('F1 macro', fontsize=9)
ax.set_xticks(lc['so_mau']); ax.set_xticklabels([f'{v:,}'.replace(',', '.') for v in lc['so_mau']], fontsize=8.5)
ax.set_ylim(0.78, 1.01)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: vn(v, 2)))
ax.tick_params(axis='y', labelsize=8.5); ax.grid(alpha=0.3); ax.legend(fontsize=8.5, loc='lower right', frameon=False)
for sp in ('top', 'right'):
    ax.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig(out / 'hinh_3_13_duong_cong_hoc_B.png', bbox_inches='tight'); plt.close(fig)
print(ab[['cv_f1_macro', 'cv_f1_sd']]); print(lc)
