"""Vẽ lại Hình 3.8 và 3.10 theo thang phần trăm (quy ước 01/12/2026: chỉ số ghi %, 2 chữ số).
Dữ liệu: outputs/crop_a_02/KNN_search.joblib (cv_results_), outputs/crop_*_02/comparison.csv. Không huấn luyện lại.
Chạy: .venv/Scripts/python.exe ve_hinh_phan_tram.py <thư mục đầu ra>"""
import sys
from pathlib import Path
import joblib
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator

plt.rcParams['font.family'] = 'Times New Roman'
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
R = Path('D:/Crop-Recommendation-ML/outputs')
pt = lambda v, d=2: f'{v:.{d}f}'.replace('.', ',')
fmt = FuncFormatter(lambda v, _: pt(v, 1))

# ---------- Hình 3.8: từng yếu tố của KNN trên A, các yếu tố khác giữ như cấu hình được chọn ----------
s = joblib.load(R / 'crop_a_02' / 'KNN_search.joblib')
r = pd.DataFrame(s.cv_results_)
best = s.best_params_
r['scale_name'] = r['param_scale'].map(lambda x: x if isinstance(x, str) else type(x).__name__)
r['metric_name'] = [('Minkowski p=3' if m == 'minkowski' else m.capitalize()) for m in r['param_knn__metric']]
bscale = best['scale'] if isinstance(best['scale'], str) else type(best['scale']).__name__
fix = {'k': ('param_knn__n_neighbors', best['knn__n_neighbors']), 'metric': ('param_knn__metric', best['knn__metric']),
       'weights': ('param_knn__weights', best['knn__weights']), 'scale': ('scale_name', bscale)}
panels = [('k', 'Số láng giềng k', None), ('scale', 'Cách biến đổi thang đo', {'passthrough': 'Giữ thang gốc'}),
          ('metric', 'Độ đo khoảng cách', None), ('weights', 'Trọng số láng giềng', None)]
xcol = {'k': 'param_knn__n_neighbors', 'scale': 'scale_name', 'metric': 'metric_name', 'weights': 'param_knn__weights'}
fig, axes = plt.subplots(2, 2, figsize=(6.3, 4.6), dpi=300)
check = {}
for ax, (key, title, ren) in zip(axes.ravel(), panels):
    m = pd.Series(True, index=r.index)
    for k2, (col, val) in fix.items():
        if k2 != key:
            m &= r[col].astype(str) == str(val)
    sub = r[m].copy()
    if key == 'k':
        sub = sub.sort_values('param_knn__n_neighbors')
    xs = [str(x) if ren is None else ren.get(str(x), str(x)) for x in sub[xcol[key]]]
    y = sub['mean_test_f1_macro'] * 100; e = sub['std_test_f1_macro'] * 100
    ax.errorbar(range(len(xs)), y, yerr=e, marker='o', markersize=3.5, color='#2f5d8a', capsize=3, linewidth=1.2)
    ax.set_xticks(range(len(xs))); ax.set_xticklabels(xs, fontsize=8.5)
    ax.set_title(title, fontsize=10); ax.tick_params(axis='y', labelsize=8.5)
    ax.yaxis.set_major_locator(MaxNLocator(nbins=5, steps=[1, 2, 5, 10])); ax.yaxis.set_major_formatter(fmt); ax.grid(alpha=0.3)
    ax.set_ylabel('F1 macro (%)', fontsize=9)
    for sp in ('top', 'right'):
        ax.spines[sp].set_visible(False)
    check[key] = dict(zip(xs, [round(v, 2) for v in y]))
fig.tight_layout(h_pad=1.2); fig.savefig(OUT / 'knn_factors_A_pt.png', bbox_inches='tight'); plt.close(fig)

# ---------- Hình 3.10: F1 macro kiểm định chéo và test của bốn mô hình ----------
names = {'KNN': 'KNN', 'GaussianNB': 'Gaussian NB', 'DecisionTree': 'Decision Tree', 'RandomForest': 'Random Forest'}
fig, axes = plt.subplots(1, 2, figsize=(6.3, 3.2), dpi=300, sharey=True)
for ax, (bo, ten) in zip(axes, (('crop_a_02', 'Bộ A'), ('crop_b_02', 'Bộ B'))):
    c = pd.read_csv(R / bo / 'comparison.csv').set_index('model').loc[list(names)]
    x = range(len(c)); w = 0.38
    cv, sd, te = c['cv_f1_macro'] * 100, c['cv_f1_sd'] * 100, c['test_f1_macro'] * 100
    ax.bar([i - w / 2 for i in x], cv, w, yerr=sd, capsize=2.5, color='#2f5d8a', edgecolor='#1d3a57', label='F1 macro kiểm định chéo (± độ lệch chuẩn)')
    ax.bar([i + w / 2 for i in x], te, w, color='#e0a030', edgecolor='#8a5a10', label='F1 macro trên tập test')
    for i in x:
        ax.text(i - w / 2, 90.3, pt(cv.iloc[i]), rotation=90, ha='center', va='bottom', fontsize=7.5, color='white')
        ax.text(i + w / 2, 90.3, pt(te.iloc[i]), rotation=90, ha='center', va='bottom', fontsize=7.5, color='black')
    ax.set_xticks(list(x)); ax.set_xticklabels(names.values(), rotation=20, ha='right', fontsize=9)
    ax.set_title(ten, fontsize=10.5); ax.set_ylim(90, 100.5); ax.grid(axis='y', alpha=0.3)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: pt(v, 0)))
    check[ten] = [pt(v) for v in cv] + [pt(v) for v in te]
axes[0].set_ylabel('F1 macro (%)', fontsize=9.5)
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc='lower center', ncol=2, fontsize=8.5, frameon=False, bbox_to_anchor=(0.5, -0.04))
fig.tight_layout(rect=(0, 0.07, 1, 1)); fig.savefig(OUT / 'so_sanh_bon_mo_hinh_pt.png', bbox_inches='tight'); plt.close(fig)
sys.stdout.reconfigure(encoding='utf8')
print(check)
