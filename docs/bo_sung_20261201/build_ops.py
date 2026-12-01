# Sinh ops.json cho Chương 3 (P5, P6, P7, LC A|B, P8+P10). Số lấy trực tiếp từ CSV.
import json, pandas as pd, joblib, numpy as np
from pathlib import Path

O = Path("D:/Crop-Recommendation-ML/outputs")
OUT = Path(__file__).parent
A, B = O / "crop_a_02", O / "crop_b_02"

def f5(x): return f"{x:.5f}".replace(".", ",")
def f3(x): return f"{x:.3f}".replace(".", ",")
def f1(x): return f"{x:.1f}".replace(".", ",")
def f2(x): return f"{x:.2f}".replace(".", ",")
def pm(m, s): return f"{f5(m)} ± {f5(s)}"

MODELS = ["KNN", "GaussianNB", "DecisionTree", "RandomForest"]
NAME = {"KNN": "KNN", "GaussianNB": "Gaussian NB", "DecisionTree": "Decision Tree", "RandomForest": "Random Forest"}

# ---------- P5: theo lớp ----------
rep = {d: {m: pd.read_csv(p / f"{m}_classification_report.csv", index_col=0) for m in MODELS} for d, p in (("A", A), ("B", B))}
order = {"A": ["rice", "blackgram", "lentil", "jute", "mothbeans", "pigeonpeas", "maize", "cotton", "kidneybeans"],
         "B": ["jackfruit", "arecanut", "maize", "cotton"]}
for d in order:  # kiểm danh sách lớp đủ và đúng
    r = rep[d]["KNN"]
    cls = [c for c in r.index if c not in ("accuracy", "macro avg", "weighted avg")]
    bad = {c for c in cls if any(rep[d][m].loc[c, "f1-score"] < 1 for m in MODELS)}
    assert bad == set(order[d]), (d, bad)

def cell(d, c, m):
    r = rep[d][m].loc[c]
    if r["f1-score"] == 1: return "1,00000"
    return f"{f5(r['f1-score'])} ({f3(r['precision'])}/{f3(r['recall'])})"

pc_rows = []
for d in ("A", "B"):
    for c in order[d]:
        n = int(rep[d]["KNN"].loc[c, "support"])
        pc_rows.append([d, f"{c} ({n})"] + [cell(d, c, m) for m in MODELS])

g = lambda d, c, m, k: rep[d][m].loc[c, k]

# ---------- P6: lưới ----------
raw = {d: {m: pd.read_csv(p / f"{m}_cv_raw.csv") for m in MODELS} for d, p in (("A", A), ("B", B))}
comp = {d: pd.read_csv(p / "comparison.csv").set_index("model") for d, p in (("A", A), ("B", B))}

def grid_rows(m):
    ra, rb = raw["A"][m], raw["B"][m]
    assert list(ra["params"]) == list(rb["params"])
    rows = []
    for i in range(len(ra)):
        p = eval(ra.loc[i, "params"])
        if m == "GaussianNB":
            e = int(round(np.log10(p["model__var_smoothing"])))
            sup = {-11: "⁻¹¹", -9: "⁻⁹", -7: "⁻⁷"}[e]
            conf = f"var_smoothing = 10{sup}"
        else:
            dep = "Độ sâu không giới hạn" if p["max_depth"] is None else f"Độ sâu {p['max_depth']}"
            conf = f"{dep}, {p['min_samples_leaf']} mẫu/lá"
        vals = []
        for d, r in (("A", ra), ("B", rb)):
            v = pm(r.loc[i, "mean_test_f1_macro"], r.loc[i, "std_test_f1_macro"])
            best = eval(comp[d].loc[m, "best_params"])
            if best == p: v += "*"
            vals.append(v)
        rows.append([NAME[m], conf] + vals)
    return rows

grid = grid_rows("DecisionTree") + grid_rows("RandomForest") + grid_rows("GaussianNB")
assert sum(r[2].endswith("*") for r in grid) == 3 and sum(r[3].endswith("*") for r in grid) == 3

def sel_folds(d, m):
    r = raw[d][m]; best = eval(comp[d].loc[m, "best_params"]) if m != "KNN" else None
    if m == "KNN":
        i = r["rank_test_f1_macro"].idxmin()
    else:
        i = [j for j in range(len(r)) if eval(r.loc[j, "params"]) == best][0]
    v = [r.loc[i, f"split{k}_test_f1_macro"] for k in range(5)]
    assert abs(np.mean(v) - comp[d].loc[m, "cv_f1_macro"]) < 1e-9
    return v

folds = {(d, m): sel_folds(d, m) for d in "AB" for m in MODELS}
fold_rows = [[d, NAME[m]] + [f5(x) for x in folds[(d, m)]] for d in "AB" for m in MODELS]

dt = {d: raw[d]["DecisionTree"] for d in "AB"}
dtA, dtB = dt["A"], dt["B"]
rfA, rfB = raw["A"]["RandomForest"], raw["B"]["RandomForest"]
rf_rng = {d: raw[d]["RandomForest"]["mean_test_f1_macro"].max() - raw[d]["RandomForest"]["mean_test_f1_macro"].min() for d in "AB"}
# giảm khi 1 -> 3 mẫu/lá (độ sâu None và 10)
drops = [(dt[d].loc[i, "mean_test_f1_macro"] - dt[d].loc[i + 1, "mean_test_f1_macro"]) * 100 for d in "AB" for i in (0, 4)]
non5 = {d: dt[d].loc[[0, 1, 4, 5], "mean_test_f1_macro"] for d in "AB"}
spread = max((non5[d].max() - non5[d].min()) * 100 for d in "AB")
dtB_est = joblib.load(B / "DecisionTree_search.joblib").best_estimator_
depthB = dtB_est.get_depth()

# ---------- LC ----------
lcA = pd.read_csv(A / "knn_learning_curve.csv"); lcB = pd.read_csv(B / "knn_learning_curve.csv")
va = lcA["validation"].tolist(); sa = lcA["validation_sd"].tolist(); sb = lcB["validation_sd"].tolist()
gains = [(va[i + 1] - va[i]) * 100 for i in range(3)]
assert (lcA["train"] == 1).all()

# ---------- mức sàn ----------
from sklearn.metrics import f1_score, accuracy_score
floor = {}
for d, p in (("A", A), ("B", B)):
    t = pd.read_csv(p / "test_predictions.csv"); vc = t["true_label"].value_counts()
    c = vc.index[0]; pred = [c] * len(t)
    floor[d] = dict(cls=c, n=int(vc.iloc[0]), N=len(t), k=t["true_label"].nunique(),
                    acc=accuracy_score(t["true_label"], pred), f1=f1_score(t["true_label"], pred, average="macro"),
                    allsame=vc.nunique() == 1)
assert floor["A"]["allsame"] and floor["B"]["cls"] == "rice"
tA = comp["A"]["test_f1_macro"]; gap_test = (tA["GaussianNB"] - tA["KNN"]) * 100
min_f1 = min(comp[d].loc[m, "test_f1_macro"] for d in "AB" for m in MODELS)

# ---------- dữ liệu train A / B cho P7 và thảo luận ----------
dsA = pd.read_csv(A / "dataset_used.csv"); trA = dsA.loc[json.load(open(A / "split.json"))["train_sample_ids"]]
gA = trA.groupby("label")
dsB = pd.read_csv(B / "dataset_used.csv"); trB = dsB.loc[json.load(open(B / "split.json"))["train_sample_ids"]]
gB = trB.groupby("label")
tpA = pd.read_csv(A / "test_predictions.csv"); tpB = pd.read_csv(B / "test_predictions.csv")
rj = tpA[(tpA.true_label == "rice") & (tpA.pred_KNN == "jute")]
hum_min_other = gA["humidity"].min().drop(["chickpea", "kidneybeans"]).min()
jk = tpB[tpB.true_label == "jackfruit"]; jk_err = jk[jk.pred_DecisionTree == "arecanut"]
# nút chia jackfruit/arecanut trong cây đã lưu
tr_ = dtB_est.tree_; fn = list(dtB_est.feature_names_in_)
node = [n for n in range(tr_.node_count) if tr_.feature[n] >= 0 and fn[tr_.feature[n]] == "humidity" and abs(tr_.threshold[n] - 79.5) < 0.1][0]
thr = tr_.threshold[node]
cnt = dict(zip(dtB_est.classes_, np.round(tr_.value[node][0] * tr_.n_node_samples[node]).astype(int)))
assert {k for k, v in cnt.items() if v} == {"arecanut", "jackfruit"}
nB = trB.label.value_counts()

# ================= TEXT =================
ops = []

# ---- P6 ----
ops.append({"op": "replace",
    "old": "Ba giá trị làm trơn phương sai trong lưới cho cùng F1 macro kiểm định chéo trên cả hai bộ, nên giá trị đứng đầu lưới (10⁻¹¹) được chọn. Với độ sâu tối đa bằng 5, Decision Tree dưới khớp rõ: F1 macro kiểm định chéo chỉ 0,312 trên A và 0,606 trên B. Lưới của Decision Tree (6 cấu hình) và Random Forest (4 cấu hình) chỉ ở mức đối chứng, nhỏ hơn nhiều so với 162 cấu hình của KNN.",
    "new": "Lưới của Decision Tree (6 cấu hình), Random Forest (4 cấu hình) và Gaussian NB (3 cấu hình) chỉ ở mức đối chứng, nhỏ hơn nhiều so với 162 cấu hình của KNN; kết quả của từng cấu hình trong ba lưới này được trình bày ở Bảng {T:luoi_doi_chung}."})

p6_blocks = [
    {"t": "table", "key": "luoi_doi_chung",
     "caption": "Bảng {T:luoi_doi_chung}: F1 macro kiểm định chéo theo từng cấu hình của ba mô hình đối chiếu",
     "header": ["Mô hình", "Cấu hình", "F1 macro CV trên A (trung bình ± SD)", "F1 macro CV trên B (trung bình ± SD)"],
     "rows": grid, "widths_cm": [2.8, 5.2, 4.0, 4.0]},
    {"t": "p", "text": "Dấu * đánh dấu cấu hình được chọn (Bảng 3.5). Random Forest có 200 cây ở mọi cấu hình. Khi hai cấu hình bằng điểm, tìm kiếm lưới giữ cấu hình đứng trước trong lưới; vì vậy Random Forest trên A được chọn với 1 mẫu/lá dù cấu hình 2 mẫu/lá cho cùng kết quả."},
    {"t": "p", "text": (
        f"Độ sâu tối đa là siêu tham số quyết định của Decision Tree. Với độ sâu 5, F1 macro kiểm định chéo chỉ {f5(dtA.loc[2,'mean_test_f1_macro'])} trên A và {f5(dtB.loc[2,'mean_test_f1_macro'])} trên B, còn điểm trên phần train cũng thấp tương ứng ({f5(dtA.loc[2,'mean_train_f1_macro'])} và {f5(dtB.loc[2,'mean_train_f1_macro'])}), tức cây dưới khớp. "
        "Cây nhị phân sâu 5 có tối đa 2⁵ = 32 lá, nhiều hơn 22 lớp của A, nên ⌈log₂22⌉ = 5 chỉ là mức vừa đủ về lý thuyết, đạt được khi mỗi phép chia tách các nhóm lớp hoàn hảo. "
        "Cây chọn ngưỡng tham lam theo Gini ở từng nút, nên các phép chia ở tầng trên chưa tách sạch các nhóm lớp, và năm tầng không đủ để cô lập từng lớp. "
        "Ở độ sâu 5, 1 hay 3 mẫu/lá cho cùng kết quả vì cây nông có lá lớn, ràng buộc này không có tác dụng. "
        f"Ở độ sâu 10 hoặc không giới hạn, tăng số mẫu tối thiểu ở lá từ 1 lên 3 làm F1 macro giảm {f1(min(drops))}–{f1(max(drops))} điểm phần trăm. "
        f"Trên B, độ sâu 10 và không giới hạn cho cùng kết quả; cây đã lưu, học trên toàn bộ tập train B, chỉ sâu {depthB} tầng.")},
    {"t": "p", "text": (
        f"Random Forest gần như không đổi theo lưới: chênh lệch giữa bốn cấu hình chỉ {f5(rf_rng['A'])} trên A và {f5(rf_rng['B'])} trên B, vì độ sâu 10 đã đủ để từng cây tách các lớp và bỏ phiếu của 200 cây làm mờ tác động của ràng buộc lên một cây. "
        "Ba giá trị var_smoothing của Gaussian NB cho cùng điểm trên cả hai bộ: lượng cộng thêm vào phương sai (var_smoothing nhân phương sai lớn nhất của các đặc trưng) quá nhỏ so với phương sai trong lớp, nên giá trị đứng đầu lưới (10⁻¹¹) được chọn. "
        f"Ngoài độ sâu 5 của Decision Tree, các cấu hình trong ba lưới chênh nhau không quá {f1(spread)} điểm phần trăm, nên lưới nhỏ đủ để các mô hình đối chiếu đạt cấu hình tốt.")},
    {"t": "p", "text": "Độ lệch chuẩn ở Bảng 3.5 tóm tắt dao động qua năm fold; Bảng {T:fold_chon} ghi điểm của từng fold với cấu hình được chọn của bốn mô hình."},
    {"t": "table", "key": "fold_chon",
     "caption": "Bảng {T:fold_chon}: F1 macro từng fold của cấu hình được chọn",
     "header": ["Bộ", "Mô hình", "Fold 1", "Fold 2", "Fold 3", "Fold 4", "Fold 5"],
     "rows": fold_rows, "widths_cm": [1.2, 3.0, 2.36, 2.36, 2.36, 2.36, 2.36]},
]
kA, gnA, dA, rA = (folds[("A", m)] for m in MODELS)
kB, gnB, dB, rB = (folds[("B", m)] for m in MODELS)
dt_gt_knn = sum(x > y for x, y in zip(dA, kA))
assert dt_gt_knn == 3 and all(g_ > k_ for g_, k_ in zip(gnA, kA))
hardB = [int(np.argmin(folds[("B", m)])) for m in ("KNN", "DecisionTree", "RandomForest")]
assert hardB == [2, 2, 2]
p6_blocks.append({"t": "p", "text": (
    f"Trên A, năm điểm fold của KNN nằm trong khoảng {f5(min(kA))}–{f5(max(kA))}, hẹp nhất trong bốn mô hình, nên độ lệch chuẩn của KNN nhỏ nhất (0,00111). "
    f"Gaussian NB và Random Forest đạt 1 ở một hoặc hai fold nhưng có fold chỉ khoảng 0,988–0,989, nên dao động lớn hơn dù trung bình cao hơn. "
    f"Decision Tree cao hơn KNN ở ba fold và thấp hơn ở hai fold, nên chênh lệch trung bình {f5(comp['A'].loc['DecisionTree','cv_f1_macro']-comp['A'].loc['KNN','cv_f1_macro'])} giữa hai mô hình không nhất quán qua các fold; ngược lại, Gaussian NB cao hơn KNN ở cả năm fold (mục 3.4.6). "
    f"Trên B, Gaussian NB và Random Forest đạt 1 ở bốn fold. Fold 3 thấp nhất với ba mô hình (KNN {f5(kB[2])}, Decision Tree {f5(dB[2])}, Random Forest {f5(rB[2])}), cho thấy thành phần của fold góp một phần vào dao động. "
    f"Decision Tree có hai fold dưới 0,975 ({f5(dB[2])} và {f5(dB[3])}), phù hợp với độ lệch chuẩn lớn nhất 0,01165.")})
ops.append({"op": "insert_after", "anchor": "Cột F1 macro tập train là trung bình tính trên phần train của từng fold.", "blocks": p6_blocks})

# ---- P7 ----
ops.append({"op": "replace_fig", "caption_startswith": "Hình 3.5:", "image": "features_by_crop",
            "caption": "Hình {F:features_by_crop}: Phân bố bảy đặc trưng theo nhãn trên tập train A"})
r_, j_ = gA.get_group("rice"), gA.get_group("jute")
p7 = (f"Các khung còn lại của Hình {{F:features_by_crop}} bổ sung ba nhận xét. "
      f"Thứ nhất, apple và grapes có P cao tương tự K (trung vị {int(gA['P'].median()['apple'])} và {int(gA['P'].median()['grapes'])}, cả hai lớp trong khoảng {int(gA['P'].min()['apple'])}–{int(gA['P'].max()['apple'])}), nên cặp P–K tách hai lớp này khỏi phần còn lại; giữa hai lớp, lượng mưa phân biệt apple ({f1(gA['rainfall'].min()['apple'])}–{f1(gA['rainfall'].max()['apple'])} mm) với grapes ({f1(gA['rainfall'].min()['grapes'])}–{f1(gA['rainfall'].max()['grapes'])} mm). "
      f"Thứ hai, chickpea (độ ẩm {f1(gA['humidity'].min()['chickpea'])}–{f1(gA['humidity'].max()['chickpea'])}%) và kidneybeans ({f1(gA['humidity'].min()['kidneybeans'])}–{f1(gA['humidity'].max()['kidneybeans'])}%) là hai lớp duy nhất có độ ẩm dưới 30%; mọi lớp khác có độ ẩm từ {f1(hum_min_other)}% trở lên. "
      f"Thứ ba, rice và jute có gần như cùng khoảng N ({int(min(r_.N.min(), j_.N.min()))}–{int(max(r_.N.max(), j_.N.max()))}), P ({int(r_.P.min())}–{int(r_.P.max())}) và K ({int(r_.K.min())}–{int(r_.K.max())}); độ ẩm của rice ({f1(r_.humidity.min())}–{f1(r_.humidity.max())}%) nằm trong khoảng của jute ({f1(j_.humidity.min())}–{f1(j_.humidity.max())}%), còn lượng mưa chỉ tách một phần (rice {f1(r_.rainfall.min())}–{f1(r_.rainfall.max())} mm, jute {f1(j_.rainfall.min())}–{f1(j_.rainfall.max())} mm). "
      f"Mẫu rice có lượng mưa gần cận trên của jute do đó rơi vào vùng của jute trên cả năm đặc trưng này: bốn mẫu rice bị KNN dự đoán thành jute ở mục 3.3.3 đều có lượng mưa {f1(rj.rainfall.min())}–{f1(rj.rainfall.max())} mm.")
assert (r_.P.min(), r_.P.max(), r_.K.min(), r_.K.max()) == (j_.P.min(), j_.P.max(), j_.K.min(), j_.K.max())
assert gA['P'].min()['apple'] == gA['P'].min()['grapes'] and gA['P'].max()['apple'] == gA['P'].max()['grapes']
ops.append({"op": "insert_after", "anchor": "Một số lớp có phân bố chồng lấn trên từng đặc trưng.", "blocks": [{"t": "p", "text": p7}]})

# ---- P5 ----
p5 = [
    {"t": "p", "text": "Bảng 3.10 chỉ đếm số mẫu bị bỏ sót của từng lớp, tức phía recall. Bảng {T:per_class} bổ sung precision, recall và F1 trên tập test cho các lớp có F1 dưới 1 ở ít nhất một mô hình. Precision thấp nghĩa là lớp nhận nhầm mẫu của lớp khác; recall thấp nghĩa là mẫu của lớp bị dự đoán sang lớp khác."},
    {"t": "table", "key": "per_class",
     "caption": "Bảng {T:per_class}: F1 (precision/recall) theo lớp trên tập test của bốn mô hình",
     "header": ["Bộ", "Lớp (số mẫu test)", "KNN", "Gaussian NB", "Decision Tree", "Random Forest"],
     "rows": pc_rows, "widths_cm": [0.9, 2.6, 3.125, 3.125, 3.125, 3.125]},
    {"t": "p", "text": "Ô ghi 1,00000 là lớp được dự đoán hoàn toàn đúng; các ô còn lại ghi F1, trong ngoặc là precision/recall."},
    {"t": "p", "text": (
        f"Với KNN trên A, rice và jute cho hai loại sai ngược nhau: rice có precision {f3(g('A','rice','KNN','precision'))} nhưng recall chỉ {f3(g('A','rice','KNN','recall'))}, còn jute có recall {f3(g('A','jute','KNN','recall'))} nhưng precision {f3(g('A','jute','KNN','precision'))}, thấp nhất trong các lớp của A. Lỗi giữa hai lớp chủ yếu đi một chiều: jute nhận bốn mẫu rice, rice chỉ nhận một mẫu jute. "
        f"Phía precision còn cho thấy ba lớp không bị bỏ sót mẫu nào nhưng mỗi lớp nhận nhầm một mẫu: cotton nhận một mẫu maize, kidneybeans và blackgram mỗi lớp nhận một mẫu pigeonpeas (precision {f3(g('A','cotton','KNN','precision'))}); ba lớp này không xuất hiện ở Bảng 3.10. "
        f"Gaussian NB chỉ có một kiểu sai là hai mẫu rice thành jute (rice recall {f3(g('A','rice','GaussianNB','recall'))}, jute precision {f3(g('A','jute','GaussianNB','precision'))}). "
        f"Ở Decision Tree trên A, 6/9 lỗi nằm trong nhóm blackgram, lentil và mothbeans: blackgram bị bỏ sót bốn mẫu (recall {f3(g('A','blackgram','DecisionTree','recall'))}), còn lentil và mothbeans mỗi lớp nhận nhầm ba mẫu (precision {f3(g('A','lentil','DecisionTree','precision'))} và {f3(g('A','mothbeans','DecisionTree','precision'))}). "
        f"Random Forest có ba lỗi ở ba lớp khác nhau, mọi F1 theo lớp từ {f5(min(rep['A']['RandomForest'].loc[order['A'],'f1-score']))} trở lên.")},
    {"t": "p", "text": (
        f"Trên B, Bảng {{T:per_class}} cho thấy phía còn lại của lỗi Decision Tree: arecanut có recall {f3(g('B','arecanut','DecisionTree','recall'))} nhưng precision chỉ {f3(g('B','arecanut','DecisionTree','precision'))} (F1 {f5(g('B','arecanut','DecisionTree','f1-score'))}) vì nhận bốn mẫu jackfruit, nên cùng một nhóm lỗi làm giảm F1 của hai lớp; nguyên nhân được phân tích ở mục {{S:thao_luan}}. "
        f"KNN và Gaussian NB chỉ sai một bản ghi maize thành cotton, làm recall của maize còn {f3(g('B','maize','KNN','recall'))} và precision của cotton còn {f3(g('B','cotton','KNN','precision'))}.")},
]
ops.append({"op": "insert_after", "anchor": "Theo Bảng 3.10, rice là lớp khó chung nhất trên tập test A", "blocks": p5})

# ---- LC ----
ops.append({"op": "replace_fig", "caption_startswith": "Hình 3.9:", "image": "lc_ab",
            "caption": "Hình {F:lc_ab}: Learning curve của KNN tối ưu trên A và B"})
ops.append({"op": "replace",
    "old": "Trên A, F1 macro trên tập train luôn bằng 1 (mục 3.3.1); chênh lệch với điểm kiểm định giảm từ 0,044 xuống 0,016 khi tăng dữ liệu.",
    "new": f"Độ lệch chuẩn kiểm định của B giảm từ {f5(sb[0])} ở {lcB.so_mau[0]} mẫu xuống {f5(sb[3])} ở 1.083 mẫu, nên kết quả giữa các fold ổn định dần khi tăng dữ liệu."})
assert all(sb[i] > sb[i + 1] for i in range(3))
lc_a = (f"Khung trái của Hình {{F:lc_ab}} là learning curve trên A. Đường train nằm ngang ở 1 do trọng số theo khoảng cách (mục 3.3.1), nên chỉ đường kiểm định mang thông tin. "
        f"F1 macro kiểm định tăng từ {f5(va[0])} ở 352 mẫu lên {f5(va[1])}, {f5(va[2])} và {f5(va[3])} ở 1.408 mẫu; mức tăng sau mỗi bước nhỏ dần ({f2(gains[0])}; {f2(gains[1])} và {f2(gains[2])} điểm phần trăm), nên đường kiểm định đã gần bão hòa. "
        f"Độ lệch chuẩn không giảm đều: lớn nhất {f5(max(sa))} ở 704 mẫu, nhỏ nhất {f5(sa[3])} ở 1.408 mẫu. "
        f"Ngay ở 25% dữ liệu, A đạt {f3(va[0])}, cao hơn nhiều mức {f3(lcB.validation[0])} của B, vì A cân bằng: 352 mẫu vẫn cho trung bình {352//22} mẫu mỗi lớp. "
        "Với A, thêm dữ liệu cùng phân bố khó nâng điểm đáng kể; lỗi còn lại tập trung ở các cặp lớp chồng lấn như rice–jute (mục 3.4.1).")
assert int(np.argmax(sa)) == 1 and list(lcA.so_mau) == [352, 704, 1056, 1408]
ops.append({"op": "insert_after", "anchor": "Trên B (Hình 3.9), hai đường tăng cùng nhau và gần như trùng", "blocks": [{"t": "p", "text": lc_a}]})

# ---- P8 + P10 ----
fa, fb = floor["A"], floor["B"]
th1 = (f"Để đọc đúng các điểm 97–100%, cần so với mức đạt được khi không dùng thông tin từ đặc trưng. Trên tập test A, cả {fa['k']} lớp đều có {fa['n']} mẫu, nên luôn đoán một lớp bất kỳ chỉ đúng {fa['n']}/{fa['N']} mẫu (Accuracy {fa['acc']*100:.2f}%, F1 macro {f5(fa['f1'])}). "
       f"Trên tập test B, lớp nhiều mẫu nhất là rice với {fb['n']}/{fb['N']} mẫu; luôn đoán rice cho Accuracy {fb['acc']*100:.2f}% và F1 macro {f5(fb['f1'])}. "
       f"F1 macro của mức sàn gần 0 vì {fa['k']-1} lớp còn lại của A ({fb['k']-1} lớp của B) không được đoán và có F1 bằng 0. "
       f"Cả bốn mô hình đều đạt F1 macro trên tập test từ {f5(min_f1)} trở lên, nên mọi khác biệt đáng bàn đều nằm giữa các mô hình mạnh: trên A, khoảng cách giữa mô hình cao nhất và thấp nhất trên tập test là {f2(gap_test)} điểm phần trăm F1 macro, ứng với {int(comp['A'].loc['GaussianNB','test_accuracy']*440+0.5)-int(comp['A'].loc['KNN','test_accuracy']*440+0.5)} mẫu.").replace("4.55%", "4,55%").replace("8.26%", "8,26%")
jkh, akh = gB.get_group("jackfruit"), gB.get_group("arecanut")
th2 = (f"Decision Tree yếu nhất trên B (F1 macro trên tập test {f5(comp['B'].loc['DecisionTree','test_f1_macro'])}, độ lệch chuẩn kiểm định chéo {f5(comp['B'].loc['DecisionTree','cv_f1_sd'])}) vì cách một cây đơn đặt ranh giới cho lớp ít mẫu. "
       f"Trong tập train B, jackfruit ({nB['jackfruit']} mẫu) và arecanut ({nB['arecanut']} mẫu) tách nhau rõ trên N ({int(jkh.N.min())}–{int(jkh.N.max())} so với {int(akh.N.min())}–{int(akh.N.max())}) và trên độ ẩm ({f2(jkh.humidity.min())}–{f2(jkh.humidity.max())}% so với {f2(akh.humidity.min())}–{f2(akh.humidity.max())}%). "
       f"Cây đã lưu tách hai lớp này tại một nút chỉ chứa chúng bằng ngưỡng độ ẩm {f2(thr)}%, điểm giữa hai giá trị gần nhau nhất của tập train. "
       f"Ở nút đó, nhiều ngưỡng trên N hay độ ẩm đều tách tập train hoàn hảo như nhau, và cây chỉ giữ một ngưỡng; ngưỡng được giữ có khe giữa hai lớp chỉ khoảng 1 điểm phần trăm độ ẩm, trong khi khe trên N là {int(akh.N.min()-jkh.N.max())} đơn vị. "
       f"Bốn mẫu jackfruit trong tập test có độ ẩm {f2(jk_err.humidity.min())}–{f2(jk_err.humidity.max())}%, vượt ngưỡng một chút nên rơi vào lá arecanut, dù N của chúng ({int(jk_err.N.min())}–{int(jk_err.N.max())}) nằm gọn trong vùng của jackfruit. "
       "Hai lớp tách rời trong tập train; lỗi sinh ra từ ranh giới của một cây dựa vào một ngưỡng học từ khoảng 20 mẫu. "
       "Random Forest dự đoán đúng cả năm mẫu jackfruit: mỗi cây học trên một mẫu bootstrap và chỉ xét một tập con đặc trưng tại mỗi nút, nên không phải cây nào cũng chia hai lớp bằng cùng ngưỡng độ ẩm, và bỏ phiếu của 200 cây bù cho sai lệch của từng ngưỡng riêng lẻ. "
       f"Dao động của Decision Tree cũng thể hiện trong kiểm định chéo: điểm từng fold trên B trải từ {f5(min(dB))} đến {f5(max(dB))} (Bảng {{T:fold_chon}}).")
assert (jk_err.humidity > thr).all() and (jk_err.N <= jkh.N.max()).all() and len(jk_err) == 4
assert (jk.pred_RandomForest == "jackfruit").all()

hc_rows = [
    ["B trùng 88% đầu vào với A và khác A chủ yếu ở năm cặp nhãn đổi tên", "Kết quả trên A và B không phải hai bằng chứng độc lập; điểm cao trên B phần lớn lặp lại A", "Đánh giá trên một nguồn dữ liệu thu thập độc lập"],
    ["Hồ sơ thu thập và gán nhãn của B chưa rõ; dữ liệu thiếu địa điểm, thời điểm và đơn vị đo của N, P, K", "Chưa xác định được phạm vi áp dụng của mô hình ngoài thực tế", "Thu thập dữ liệu thực địa có địa điểm, mùa vụ và đơn vị đo rõ ràng"],
    ["Tập test của A và B đã được xem trong những lần phát triển trước", "Điểm test có thể cao hơn hiệu quả thực trên dữ liệu chưa từng dùng", "Giữ riêng một tập test mới, chỉ dùng một lần sau khi chốt mô hình"],
    ["Kết quả chỉ dùng một seed (42) cho chia dữ liệu và kiểm định chéo", "Độ lệch chuẩn chỉ phản ánh năm fold của một cách chia; thứ hạng các mô hình có điểm sát nhau, như Random Forest và Gaussian NB trên A, có thể đổi", "Lặp kiểm định chéo với nhiều seed và báo khoảng dao động"],
    [f"Bốn lớp của B ({', '.join(sorted(tpB.true_label.value_counts()[lambda s: s == 5].index))}) chỉ có năm mẫu test", "Mỗi mẫu sai làm recall của lớp giảm 0,2; F1 macro trên tập test B nhạy với vài mẫu", "Bổ sung mẫu cho các lớp nhỏ; lặp chia dữ liệu nhiều lần"],
    ["Mức tăng của bước tối ưu cấu hình được đo trên chính các fold dùng để chọn", "Mức tăng 1,33 và 3,82 điểm phần trăm là ước lượng lạc quan", "Kiểm định chéo lồng nhau"],
    ["Kiểm định thống kê mới thực hiện cho một số cặp mô hình trên tập test; so sánh theo fold chỉ mang tính mô tả", "Thứ hạng giữa nhiều cặp mô hình chưa được khẳng định bằng kiểm định", "Mở rộng kiểm định thống kê cho mọi cặp mô hình"],
    ["Điểm top-3 là tỷ lệ phiếu láng giềng, chưa được hiệu chỉnh thành xác suất", "Điểm top-3 không đọc được như xác suất cây trồng phù hợp", "Hiệu chỉnh điểm dự đoán thành xác suất"],
]
p8 = [
    {"t": "h2", "key": "thao_luan_han_che", "text": "Thảo luận và hạn chế"},
    {"t": "h3", "key": "thao_luan", "text": "Thảo luận"},
    {"t": "p", "text": th1},
    {"t": "p", "text": th2},
    {"t": "h3", "key": "han_che", "text": "Hạn chế của thực nghiệm"},
    {"t": "p", "text": "Bảng {T:han_che} tổng hợp các hạn chế của thực nghiệm, ảnh hưởng của từng hạn chế tới kết luận và hướng khắc phục."},
    {"t": "table", "key": "han_che", "caption": "Bảng {T:han_che}: Hạn chế của thực nghiệm và hướng khắc phục",
     "header": ["Hạn chế", "Ảnh hưởng tới kết luận", "Hướng khắc phục"], "rows": hc_rows, "widths_cm": [5.6, 5.8, 4.6]},
    {"t": "p", "text": "Hai hạn chế đầu ảnh hưởng nhiều nhất: các kết luận của chương có giá trị với dữ liệu cùng phân bố với A, chưa phải với dữ liệu đồng ruộng."},
]
ops.append({"op": "insert_after", "anchor": "Cả bốn trường hợp cho kết quả đúng với thiết kế.", "blocks": p8})

ops.append({"op": "replace",
    "old": "Các kết quả cần được đọc trong giới hạn của dữ liệu: B phần lớn trùng đầu vào với A, tập test của hai bộ đã từng được sử dụng trong quá trình phát triển và các lớp tách nhau rất rõ.",
    "new": "Mọi mô hình vượt xa mức sàn đoán theo một lớp (F1 macro dưới 0,01). Các kết quả cần được đọc trong những hạn chế ở mục {S:han_che}, quan trọng nhất là B phần lớn trùng đầu vào với A, tập test của hai bộ đã từng được sử dụng trong quá trình phát triển và các lớp tách nhau rất rõ."})
ops.append({"op": "replace",
    "old": "Thực nghiệm còn một số hạn chế. Hồ sơ thu thập và gán nhãn của B chưa rõ. B có 88% mẫu trùng đầu vào với A và khác A chủ yếu ở năm cặp nhãn đổi tên, nên kết quả A và B không phải hai bằng chứng độc lập. Dữ liệu thiếu thông tin địa điểm, thời điểm và đơn vị đo của N, P, K. Các tập test đã được xem trong những lần phát triển trước. Một số lớp của B chỉ có năm mẫu test. Kiểm định thống kê mới thực hiện cho một số cặp mô hình trên tập test, còn so sánh theo fold chỉ mang tính mô tả. Kết quả chưa được lặp với nhiều seed. Mức tăng của bước tối ưu cấu hình được đo trên chính các fold dùng để chọn. Điểm top-3 là tỷ lệ phiếu láng giềng, chưa được hiệu chỉnh thành xác suất.",
    "new": "Các hạn chế của thực nghiệm được tổng hợp ở mục {S:han_che}; quan trọng nhất là B có 88% mẫu trùng đầu vào với A nên hai bộ không phải hai bằng chứng độc lập, và các tập test đã được xem trong những lần phát triển trước."})

json.dump(ops, open(OUT / "ops.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(ops))
