"""Hình 2.2: sơ đồ quy trình thực nghiệm tổng thể (vẽ bằng matplotlib, nội dung bám mục 2.2.4, 2.5 và Bảng 2.6)."""
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams['font.family'] = 'Times New Roman'
out = sys.argv[1]
fig, ax = plt.subplots(figsize=(6.3, 3.9), dpi=300)
ax.set_xlim(0, 100); ax.set_ylim(0, 62); ax.axis('off')
K = '#222222'


def box(x, y, w, h, text, fill='#ffffff', bold=False, fs=7.9):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.4,rounding_size=1.2',
                                linewidth=0.9, edgecolor=K, facecolor=fill))
    ax.text(x + w / 2, y + h / 2, text, ha='center', va='center', fontsize=fs,
            fontweight='bold' if bold else 'normal', linespacing=1.25)


def arrow(x1, y1, x2, y2, dashed=False):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>', mutation_scale=9,
                                 linewidth=0.9, color=K, linestyle='--' if dashed else '-'))


def note(x, y, text, ha='center'):
    ax.text(x, y, text, fontsize=7.6, style='italic', ha=ha, va='center', color='#333333')


# Hàng trên: dữ liệu -> làm sạch -> chia tập
box(2, 46, 27, 12, 'Hai bộ dữ liệu A và B\n(7 đặc trưng số,\nnhãn tên cây)', '#eef2f7', True)
box(36.5, 46, 27, 12, 'Kiểm tra chất lượng,\nthống nhất định dạng,\nloại bản ghi trùng')
box(71, 46, 27, 12, 'Chia tập train/tập test\nkhoảng 80/20, phân tầng\ntheo nhãn, seed 42')
arrow(29.8, 52, 35.7, 52)
arrow(64.3, 52, 70.2, 52)

# Khung các bước chỉ dùng tập train
ax.add_patch(FancyBboxPatch((1.2, 17.2), 63.3, 21.3, boxstyle='round,pad=0.3,rounding_size=1.5',
                            linewidth=0.8, edgecolor='#777777', facecolor='none', linestyle=(0, (4, 3))))
note(36.5, 36.6, 'Chỉ dùng tập train', ha='left')
box(2, 19, 29, 15, 'Kiểm định chéo 5 fold\n(thang đo fit riêng từng fold)\n'
                   'tìm kiếm lưới 162 cấu hình KNN;\nđối chiếu Gaussian NB,\nDecision Tree, Random Forest', '#eef2f7', fs=7.3)
box(36.5, 19, 27, 15, 'Chọn cấu hình có\nF1 macro trung bình\ncao nhất, huấn luyện lại\ntrên toàn tập train')
arrow(31.8, 26.5, 35.7, 26.5)

# tập train: gấp khúc từ ô chia tập xuống ô kiểm định chéo
ax.plot([78, 78, 16.5], [45.2, 41.5, 41.5], color=K, linewidth=0.9)
arrow(16.5, 41.6, 16.5, 34.9)
note(47, 43.0, 'tập train')

# Đánh giá trên tập test
box(71, 19, 27, 15, 'Đánh giá một lần trên\ntập test: Accuracy,\nF1 macro, ma trận\nnhầm lẫn, phân tích lỗi')
arrow(64.3, 26.5, 70.2, 26.5)
arrow(91, 45.2, 91, 34.9, dashed=True)
note(92.3, 40, 'tập test', ha='left')

# Hàng dưới: lưu mô hình -> ứng dụng
box(71, 2, 27, 10, 'Lưu gói mô hình KNN\n(cấu hình đã chọn)')
box(36.5, 2, 27, 10, 'Ứng dụng web minh họa\n(khuyến nghị top-3)', '#eef2f7')
arrow(84.5, 18.2, 84.5, 12.8)
arrow(70.2, 7, 64.3, 7)

fig.savefig(out, bbox_inches='tight', pad_inches=0.03)
print('saved', out)
