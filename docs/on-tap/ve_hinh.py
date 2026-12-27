"""Vẽ hình cho on-tap.html (dùng h1–h4) từ kết quả lần chạy 09. Chạy ở gốc repo: python docs/on-tap/ve_hinh.py"""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

GOC = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(GOC))
import demo_core as dc

RA = Path(__file__).parent / "hinh"
XANH, CAM, LAM, XAM = "#3f6b28", "#e39a2d", "#4a6fc0", "#9a9a92"
F = dc.FEATURES
TEN = {"N": "N", "P": "P", "K": "K", "temperature": "Nhiệt độ", "humidity": "Độ ẩm", "ph": "pH", "rainfall": "Lượng mưa"}
MAU = pd.Series(dict(N=85, P=40, K=40, temperature=26, humidity=80, ph=6.5, rainfall=200), dtype=float)[F]
plt.rcParams.update({"font.family": "Segoe UI", "font.size": 14, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#8a8a82", "axes.titlesize": 14.5, "axes.titleweight": "bold", "axes.titlelocation": "left"})

def so(v, n=2):
    return f"{v:.{n}f}".replace(".", ",")

def luu(fig, ten):
    fig.savefig(RA / ten, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)

A, B = dc.load_run("A"), dc.load_run("B")
tr = {"A": A.data.loc[A.train_ids], "B": B.data.loc[B.train_ids]}

# Hình 1: ba cây dễ tách của A và ba cây khó tách của B
fig, ax = plt.subplots(1, 2, figsize=(7.6, 4.3))
for a, bo, cay, tua in ((ax[0], "A", ("rice", "muskmelon", "grapes"), "Bộ A: ba cây dễ tách"),
                        (ax[1], "B", ("banana", "coconut", "papaya"), "Bộ B: ba cây khó tách")):
    ten = {"rice": "Lúa", "muskmelon": "Dưa lưới", "grapes": "Nho", "banana": "Chuối", "coconut": "Dừa", "papaya": "Đu đủ"}
    for c, mau, dau in zip(cay, (XANH, CAM, LAM), "o^s"):
        q = tr[bo][tr[bo].label == c]
        q = q.sample(min(len(q), 80), random_state=42)
        a.scatter(q.K, q.N, s=26, c=mau, marker=dau, alpha=.8, edgecolor="white", linewidth=.5, label=ten[c])
    a.set(title=tua, xlabel="K (kali)", ylabel="N (nitơ)", xlim=(0, 215), ylim=(-5, 238))
    a.legend(frameon=False, fontsize=12.5, loc="upper left", ncol=3, handletextpad=0, columnspacing=.4, borderaxespad=0)
fig.tight_layout(w_pad=2)
luu(fig, "h1_de_kho.png")

# Hình 2: 15 láng giềng của mẫu ví dụ trên A
def lang_gieng(r, t, k):
    lo, hi = t[F].min(), t[F].max()
    d = ((t[F] - MAU).abs() / (hi - lo)).sum(axis=1).sort_values(kind="stable")[:k]
    return d, t.label[d.index]
d, nhan = lang_gieng(A, tr["A"], 15)
print("lang gieng A", nhan.value_counts().to_dict())
fig, a = plt.subplots(figsize=(7.6, 1.9))
x = np.arange(1, 16)
for c, mau, chu in (("jute", XANH, "Đ"), ("rice", CAM, "L")):
    m = (nhan == c).values
    a.scatter(x[m], np.zeros(m.sum()), s=520, c=mau, edgecolor="white")
    for i in x[m]:
        a.text(i, -.03, chu, ha="center", va="center", color="white" if c == "jute" else "#2a2a26", weight="bold")
for i, v in zip(x, d):
    a.text(i, -.95, so(v), ha="center", va="center", fontsize=11.5, color="#55554f")
a.text(.5, .95, "gần nhất", fontsize=12.5, color="#55554f"); a.text(15.5, .95, "xa nhất trong 15 mẫu", fontsize=12.5, color="#55554f", ha="right")
a.set(xlim=(.3, 15.7), ylim=(-1.3, 1.4)); a.axis("off")
luu(fig, "h2_15_lang_gieng.png")

# Hình 3: phần đóng góp trung bình của từng chỉ số vào khoảng cách trên B
def ty_trong(X):
    n = len(X); h = 2 * np.arange(1, n + 1) - n - 1
    s = np.array([h @ np.sort(X[c].values) for c in F]); return 100 * s / s.sum()
t = tr["B"][F]
goc, chuan = ty_trong(t), ty_trong((t - t.min()) / (t.max() - t.min()))
print("goc", dict(zip(F, goc.round(1))), "chuan", dict(zip(F, chuan.round(1))))
fig, ax = plt.subplots(1, 2, figsize=(7.6, 3.4), sharey=True)
for a, v, tua in ((ax[0], goc, "Thang gốc"), (ax[1], chuan, "Sau chuẩn hóa MinMax")):
    y = np.arange(7)[::-1]
    a.barh(y, v, color=[CAM if c == "rainfall" else XAM for c in F], height=.62)
    for yy, vv in zip(y, v):
        a.text(vv + 1.2, yy, so(vv, 1) + "%", va="center", fontsize=12.5)
    a.set(title=tua, xlim=(0, 104), yticks=y, yticklabels=[TEN[c] for c in F]); a.xaxis.set_visible(False)
    a.spines["bottom"].set_visible(False); a.tick_params(length=0)
fig.tight_layout(w_pad=2)
luu(fig, "h3_chuan_hoa.png")

# Hình 4: điểm train và kiểm định theo k
k = pd.read_csv(GOC / "outputs/crop_a_09/KNN_cau_hinh_chung.csv")
k = k[k.cau_hinh.str.contains("manhattan") & k.cau_hinh.str.contains("MinMax") & k.cau_hinh.str.contains("uniform")].copy()
k["k"] = k.cau_hinh.str.extract(r"n_neighbors': (\d+)").astype(int); k = k.sort_values("k")
print(k[["k", "train_f1_A", "cv_f1_A", "train_f1_B", "cv_f1_B"]].round(4).to_string(index=False))
fig, ax = plt.subplots(1, 2, figsize=(7.6, 4.0), sharey=True)
for a, bo in zip(ax, "AB"):
    a.axvline(15, color="#cfcfc6", lw=1.2, zorder=0)
    a.plot(k.k, 100 * k[f"train_f1_{bo}"], color=XAM, marker="s", ms=5, lw=2, label="Phần train")
    a.plot(k.k, 100 * k[f"cv_f1_{bo}"], color=XANH, marker="o", ms=5.5, lw=2, label="Phần kiểm định")
    a.set(title=f"Bộ {bo}", xlabel="k (số láng giềng)", ylim=(70, 101), xticks=[1, 5, 11, 15, 21, 31])
ax[0].set_ylabel("F1 macro (%)"); ax[0].legend(frameon=False, fontsize=12.5, loc="lower left")
ax[1].text(15.5, 71, "k = 15", fontsize=12.5, color="#55554f")
fig.tight_layout(w_pad=2)
luu(fig, "h4_theo_k.png")

# Hình 5: chân dung hình chuông của Gaussian NB
def chuong(x, v):
    return np.exp(-((x - v.mean()) ** 2) / (2 * v.std(ddof=0) ** 2)) / (v.std(ddof=0) * np.sqrt(2 * np.pi))
fig, ax = plt.subplots(1, 2, figsize=(7.6, 3.6))
for a, bo, cay, x, o in ((ax[0], "A", (("jute", XANH, "Đay"), ("rice", CAM, "Lúa")), np.linspace(120, 340, 400), np.arange(140, 311, 10)),
                         (ax[1], "B", (("rice", CAM, "Lúa"),), np.linspace(0, 4000, 400), np.arange(200, 3801, 200))):
    for c, mau, ten in cay:
        v = tr[bo][tr[bo].label == c].rainfall
        a.hist(v, bins=o, density=True, color=mau, alpha=.35, edgecolor="white")
        a.plot(x, chuong(x, v), color=mau, lw=2.4, label=ten)
        print(bo, c, "mua TB", round(v.mean(), 1), "SD", round(v.std(ddof=0), 1), "1200-1600:", int(v.between(1200, 1600).sum()), "/", len(v))
    a.set(xlabel="Lượng mưa (mm)", yticks=[]); a.spines["left"].set_visible(False)
    a.legend(frameon=False, fontsize=12.5, loc="upper right")
ax[0].axvline(200, color="#55554f", lw=1.3, ls="--")
ax[0].set_title("Bộ A: phủ đúng vùng"); ax[1].set_title("Bộ B: lệch xa")
fig.tight_layout(w_pad=2)
luu(fig, "h5_chan_dung.png")

# Hình 6: F1 macro trên tập test
fig, ax = plt.subplots(1, 2, figsize=(7.6, 2.8), sharey=True)
from sklearn.metrics import f1_score
TM = {"KNN": "KNN", "GaussianNB": "Gaussian NB", "DecisionTree": "Decision Tree", "RandomForest": "Random Forest"}
for a, r, bo in ((ax[0], A, "A"), (ax[1], B, "B")):
    v = [100 * f1_score(r.test.true_label, r.test["pred_" + m], average="macro") for m in TM]
    print(bo, [round(z, 2) for z in v]); y = np.arange(4)[::-1]
    a.barh(y, v, color=[XANH, XAM, XAM, XAM], height=.6)
    for yy, vv in zip(y, v):
        a.text(vv + 1.5, yy, so(vv), va="center", fontsize=13)
    a.set(title=f"Bộ {bo}", xlim=(0, 130), yticks=y, yticklabels=list(TM.values())); a.xaxis.set_visible(False)
    a.spines["bottom"].set_visible(False); a.tick_params(length=0)
fig.tight_layout(w_pad=2)
luu(fig, "h6_ket_qua.png")

# Số liệu dùng trong bài
for bo, r in (("A", A), ("B", B)):
    e = r.test[r.test.pred_KNN != r.test.true_label]
    print(bo, "loi", len(e), e.groupby(["true_label", "pred_KNN"]).size().nlargest(5).to_dict())
q = B.test[B.test.true_label == "banana"]; print("banana dung", (q.pred_KNN == "banana").sum(), len(q), "bi goi la banana", (B.test.pred_KNN == "banana").sum())
b3 = tr["B"][tr["B"].label.isin(["banana", "coconut", "papaya"])]; print(b3.groupby("label")[F].agg(["min", "max"]).round(1).to_string())
