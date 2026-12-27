"""Web minh họa đề tài khuyến nghị cây trồng bằng KNN (nhóm 08).

Chạy:  streamlit run app.py
Bốn tab: gợi ý cây trồng, dữ liệu, mô hình, kết quả. Ứng dụng chỉ nạp mô hình và kết quả đã lưu
trong outputs/crop_{a,b}_09, không huấn luyện lại. Màu và font ở .streamlit/config.toml.
"""
from html import escape

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

import demo_core as dc

st.set_page_config(page_title="Khuyến nghị cây trồng · Nhóm 08", page_icon="🌾", layout="wide")

st.html(
    """
<style>
[class*="st-key-panel_"], [class*="st-key-card_"] {
  background: #fffdf7;
  box-shadow: 0 1px 2px rgba(61,50,38,.05), 0 8px 24px rgba(61,50,38,.06);}
.st-key-card_0, .st-key-card_main {background: #fffaea; border-color: #d9a521 !important;}
.st-key-panel_result {scroll-margin-top: 70px;}
.page-head {display: flex; align-items: center; gap: 14px; padding: 14px 22px; border-radius: 14px;
  background: linear-gradient(100deg, #eef3e2 0%, #f7efd9 100%); border: 1px solid #ddd0b4;}
.page-head .leaf {font-size: 38px;}
.page-head h1 {font-family: 'Lora', serif; font-size: 1.8rem; margin: 0; padding: 0; color: #3d3226;}
.page-head p {margin: 2px 0 0; color: #5a4630;}
.crop-icon {font-size: 52px; line-height: 1.1; margin: 0;}
.votes {display: flex; flex-wrap: wrap; gap: 8px; margin: 4px 0 10px;}
.votes span {width: 44px; height: 44px; border-radius: 50%; border: 3px solid; background: #fffdf7;
  display: grid; place-items: center; font-size: 21px;}
.legend {display: flex; flex-wrap: wrap; gap: 6px 18px; color: #3d3226;}
.legend i {display: inline-block; width: 12px; height: 12px; border-radius: 50%; margin-right: 6px;}
.steps {display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 14px; counter-reset: s;}
.steps div {background: #faf6ec; border: 1px solid #e6dbc2; border-radius: 12px; padding: 14px 16px; color: #4d3f2e;}
.steps b {display: block; color: #35591f; margin-bottom: 4px;}
.steps b::before {counter-increment: s; content: counter(s) ". ";}
.tbl {width: 100%; border-collapse: collapse; color: #3d3226;}
.tbl th {text-align: left; font-weight: 700; color: #5a4630; border-bottom: 2px solid #cdbf9f; padding: 8px 10px;}
.tbl td {border-bottom: 1px solid #ece2cb; padding: 8px 10px; vertical-align: top;}
.tbl .num {text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap;}
.tbl tr.main td {background: #f1f5e6; font-weight: 700;}
.scroll {overflow-x: auto;}
.bars {display: grid; grid-template-columns: auto 1fr auto; gap: 10px 14px; align-items: center; color: #3d3226;}
.bars .track {height: 14px; border-radius: 4px; background: #efe6d2;}
.bars .track i {display: block; height: 100%; border-radius: 4px;}
.bars b {font-variant-numeric: tabular-nums;}
[data-testid="stTabs"] [role="tab"] p {font-size: 1.05rem; font-weight: 700;}
.chips {display: flex; flex-wrap: wrap; gap: 8px;}
.chip {background: #faf6ec; border: 1px solid #ddd0b4; border-radius: 999px; padding: 3px 12px; color: #4d3f2e; white-space: nowrap;}
.foot {text-align: center; color: #6b5a45; font-size: .85rem; padding: 10px 0;}
@media (max-width: 640px) {.page-head .leaf {display: none;} .page-head h1 {font-size: 1.4rem;}}
</style>
"""
)


@st.cache_resource(show_spinner="Đang nạp mô hình đã lưu…")
def get_run(name: str) -> dc.DemoRun:
    return dc.load_run(name)


@st.cache_resource(show_spinner="Đang nạp mô hình đã lưu…")
def get_model(name: str, key: str):
    return dc.load_model(get_run(name), key)


EXAMPLE = {"N": 85.0, "P": 40.0, "K": 40.0, "temperature": 26.0,
           "humidity": 80.0, "ph": 6.5, "rainfall": 200.0}
LIMITS = {  # (min, max, step, format)
    "N": (0.0, 300.0, 1.0, "%.0f"), "P": (0.0, 300.0, 1.0, "%.0f"), "K": (0.0, 300.0, 1.0, "%.0f"),
    "temperature": (-10.0, 60.0, 0.1, "%.2f"), "humidity": (0.0, 100.0, 0.5, "%.2f"),
    "ph": (0.0, 14.0, 0.05, "%.2f"), "rainfall": (0.0, 5000.0, 1.0, "%.2f"),
}
ICONS = {"N": ":material/science:", "P": ":material/science:", "K": ":material/science:",
         "temperature": ":material/thermostat:", "humidity": ":material/humidity_percentage:",
         "ph": ":material/water_ph:", "rainfall": ":material/rainy:"}
CROP_COLORS = ["#3f6b28", "#e39a2d", "#4a6fc0"]  # ba cây, theo thứ tự hạng hoặc thứ tự trong hình
OTHER_COLOR = "#a89b86"
GREEN, GRAY = "#4f7a34", "#8b8069"


# ---------------------------------------------------------------- Hàm hiển thị
def vn(value: float, digits: int = 2, trim: bool = True) -> str:
    """Số kiểu Việt Nam: dấu phẩy thập phân, dấu chấm ngăn hàng nghìn."""
    text = f"{value:,.{digits}f}"
    if trim and "." in text:
        text = text.rstrip("0").rstrip(".")
    return text.translate(str.maketrans(",.", ".,"))


def pct(value: float) -> str:
    return vn(value, 2, trim=False)


def crop_cell(name: str) -> str:
    """Tên cây trong bảng, không xuống dòng."""
    return escape(dc.crop_name(name)).replace(" ", "&nbsp;")


def table(head: list[str], rows: list[list[str]], num_from: int = 1, main: int | None = None) -> None:
    """Bảng HTML: các cột từ num_from trở đi căn phải; hàng `main` được tô nổi."""
    cls = lambda i: ' class="num"' if i >= num_from else ""
    body = "".join(f'<tr{" class=main" if r == main else ""}>'
                   + "".join(f"<td{cls(i)}>{c}</td>" for i, c in enumerate(row)) + "</tr>"
                   for r, row in enumerate(rows))
    st.html('<div class="scroll"><table class="tbl"><tr>'
            + "".join(f"<th{cls(i)}>{h}</th>" for i, h in enumerate(head)) + f"</tr>{body}</table></div>")


def steps(items: list[tuple[str, str]]) -> None:
    st.html('<div class="steps">' + "".join(f"<div><b>{a}</b>{b}</div>" for a, b in items) + "</div>")


def bars(names: list[str], values: list[float], main: int = 0) -> None:
    st.html('<div class="bars">' + "".join(
        f'<span>{n}</span><div class="track"><i style="width:{v:.2f}%;background:{GREEN if i == main else "#b9ab90"}"></i></div>'
        f"<b>{pct(v)}</b>" for i, (n, v) in enumerate(zip(names, values))) + "</div>")


def line_chart(data: pd.DataFrame, x_title: str, mark: float | None = None) -> None:
    """Hai đường: phần train (xám, nét đứt) và phần kiểm định (xanh)."""
    long = data.melt("x", var_name="phan", value_name="f1")
    long["phan"] = long["phan"].map({"train": "Phần train", "kiem_dinh": "Phần kiểm định"})
    long["F1 macro"] = long["f1"].map(lambda v: pct(v) + "%")
    names = ["Phần kiểm định", "Phần train"]
    base = alt.Chart(long).encode(
        x=alt.X("x:Q", title=x_title, axis=alt.Axis(values=data["x"].tolist(), grid=False, format="d")),
        y=alt.Y("f1:Q", title="F1 macro (%)", scale=alt.Scale(domain=[70, 100])),
        color=alt.Color("phan:N", title=None, scale=alt.Scale(domain=names, range=[GREEN, GRAY]),
                        legend=alt.Legend(orient="top", symbolType="stroke", symbolStrokeWidth=3, symbolSize=300)),
        tooltip=[alt.Tooltip("phan:N", title="Đường"), alt.Tooltip("x:Q", title=x_title), "F1 macro:N"])
    chart = base.mark_line(strokeWidth=2.5).encode(
        strokeDash=alt.StrokeDash("phan:N", scale=alt.Scale(domain=names, range=[[1, 0], [5, 4]]), legend=None)
    ) + base.mark_point(size=60, filled=True, opacity=1)
    if mark is not None:
        chart = alt.Chart(pd.DataFrame({"x": [mark]})).mark_rule(color="#cdbf9f", strokeWidth=2).encode(x="x:Q") + chart
    st.altair_chart(chart.properties(height=280, background="transparent"), width="stretch")


def scatter(run: dc.DemoRun, crops: tuple[str, ...]) -> None:
    """Ba cây trên mặt phẳng Kali – Nitơ, tối đa 80 mẫu train mỗi cây."""
    train = run.data.loc[run.train_ids]
    d = pd.concat([train[train["label"] == c].head(80) for c in crops])
    d = d.assign(cay=d["label"].map(lambda c: dc.CROP_VI[c][0]))[["cay", "N", "K"]]
    names = [dc.CROP_VI[c][0] for c in crops]
    st.altair_chart(alt.Chart(d).mark_point(filled=True, size=55, opacity=.8).encode(
        x=alt.X("K:Q", title="Kali (K)", scale=alt.Scale(domain=[0, 210])),
        y=alt.Y("N:Q", title="Nitơ (N)", scale=alt.Scale(domain=[0, 210])),
        color=alt.Color("cay:N", title=None, scale=alt.Scale(domain=names, range=CROP_COLORS), legend=alt.Legend(orient="top")),
        shape=alt.Shape("cay:N", title=None, scale=alt.Scale(domain=names, range=["circle", "square", "triangle-up"])),
        tooltip=[alt.Tooltip("cay:N", title="Cây"), alt.Tooltip("N:Q", title="Nitơ"), alt.Tooltip("K:Q", title="Kali")],
    ).properties(height=300, background="transparent"), width="stretch")


def confusion_chart(run: dc.DemoRun) -> None:
    d = dc.confusion(run)
    d["Cây thật"], d["Cây dự đoán"] = (d[c].map(lambda x: dc.CROP_VI[x][0]) for c in ("that", "doan"))
    d["dung"] = d["that"] == d["doan"]
    order = sorted(d["Cây thật"].unique())
    base = alt.Chart(d).encode(
        x=alt.X("Cây dự đoán:N", sort=order, scale=alt.Scale(domain=order), axis=alt.Axis(labelAngle=-45, orient="top")),
        y=alt.Y("Cây thật:N", sort=order, scale=alt.Scale(domain=order)),
        tooltip=["Cây thật:N", "Cây dự đoán:N", alt.Tooltip("so_mau:Q", title="Số mẫu")])
    cells = base.mark_rect(stroke="#fffdf7", strokeWidth=2).encode(
        color=alt.condition("datum.dung", alt.value("#cfdcbb"), alt.value("#f3d3a4")))
    st.altair_chart((cells + base.mark_text(fontSize=12, color="#3d3226").encode(text="so_mau:Q"))
                    .properties(height=max(460, 26 * len(order) + 90), background="transparent"), width="stretch")


def votes_html(nb: pd.DataFrame, colors: dict) -> str:
    dots = "".join(
        f'<span style="border-color:{colors.get(r.label, OTHER_COLOR)}" '
        f'title="Láng giềng {i}: {escape(dc.crop_name(r.label))}, khoảng cách {vn(r.khoang_cach, 3)}">'
        f'{dc.CROP_VI.get(r.label, (r.label, "🌱"))[1]}</span>'
        for i, r in enumerate(nb.itertuples(), 1))
    counts = nb["label"].value_counts()
    named = [(c, color) for c, color in colors.items() if c in counts]
    items = [f'<span><i style="background:{color}"></i>{escape(dc.crop_name(c))}: {counts[c]} phiếu</span>'
             for c, color in named]
    rest = len(nb) - sum(counts[c] for c, _ in named)
    if rest:
        items.append(f'<span><i style="background:{OTHER_COLOR}"></i>Cây khác: {rest} phiếu</span>')
    return f'<div class="votes">{dots}</div><div class="legend">{"".join(items)}</div>'


# ---------------------------------------------------------------- Trạng thái ô nhập
def set_inputs(values: dict | None, truth: str | None = None) -> None:
    """Điền (hoặc xóa) bảy ô nhập. Kết quả cũ bị bỏ; mô hình chỉ chạy khi bấm nút Gợi ý cây trồng."""
    for f in dc.FEATURES:
        low, high, _, _ = LIMITS[f]
        st.session_state[f"in_{f}"] = None if values is None else float(min(max(values[f], low), high))
    # Nhãn thật đi kèm đúng bộ số của bản ghi test; sửa số thì nhãn không còn áp dụng.
    st.session_state["test_record"] = None if truth is None else (current_inputs(), truth)
    st.session_state["result"] = None


def current_inputs() -> dict:
    return {f: st.session_state.get(f"in_{f}") for f in dc.FEATURES}


def switch_dataset() -> None:
    """Giữ giá trị ô nhập khi đổi bộ, bỏ kết quả của bộ cũ."""
    for f in dc.FEATURES:
        st.session_state[f"in_{f}"] = st.session_state.get(f"in_{f}")
    st.session_state["test_record"] = None
    st.session_state["result"] = None


def fill_test(run: dc.DemoRun) -> None:
    sample, label, _ = dc.random_test_sample(run, np.random.default_rng())
    set_inputs(sample, truth=label)


def fill_uniform(run: dc.DemoRun) -> None:
    set_inputs(dc.random_uniform_sample(run, np.random.default_rng()))


def switch_models() -> None:
    """Đổi lựa chọn mô hình khi đang có kết quả thì chạy lại ngay với cùng mẫu."""
    if not st.session_state["models"]:  # luôn giữ ít nhất một mô hình
        st.session_state["models"] = st.session_state["last_models"]
    st.session_state["last_models"] = st.session_state["models"]
    old = st.session_state["result"]
    if old is not None:
        st.session_state["result"] = {**old, "preds": predict_all(get_run(st.session_state["dataset"]), old["sample"])}


def score_text(key: str, score: float) -> str:
    if key == "KNN_final":
        return f"{round(score * 15)}/15 phiếu"
    if key == "RandomForest":
        return f"{round(score * 200)}/200 cây quyết định"
    return f"Điểm {vn(100 * score, 1)}%"


def show_one(run: dc.DemoRun, key: str, top: pd.DataFrame) -> None:
    """Một mô hình: tối đa ba cây, xếp theo điểm."""
    for rank, (col, row) in enumerate(zip(st.columns(3), top.itertuples())):
        vi, icon = dc.CROP_VI.get(row.cay_trong, (row.cay_trong, "🌱"))
        with col.container(border=True, key=f"card_{rank}", height="stretch"):
            st.html(f'<p class="crop-icon">{icon}</p>')
            st.markdown(f"#### {escape(vi)}")
            if rank == 0:
                st.badge("Phù hợp nhất", icon=":material/star:", color="orange")
            else:
                st.badge(f"Hạng {rank + 1}", color="gray")
            st.progress(float(row.diem), text=score_text(key, float(row.diem)))


def show_many(preds: dict, truth: str | None) -> None:
    """Nhiều mô hình: mỗi mô hình một thẻ, đặt cạnh nhau, cùng một mẫu."""
    for col, (key, (top, _)) in zip(st.columns(len(preds)), preds.items()):
        first = top.iloc[0]
        vi, icon = dc.CROP_VI.get(first["cay_trong"], (first["cay_trong"], "🌱"))
        with col.container(border=True, key="card_main" if key == "KNN_final" else f"card_{key}", height="stretch"):
            st.markdown(f"**{dc.MODEL_NAMES[key]}**")
            st.html(f'<p class="crop-icon">{icon}</p>')
            st.markdown(f"#### {escape(vi)}")
            if truth:
                ok = first["cay_trong"] == truth
                st.badge("Đúng" if ok else "Sai", icon=":material/check:" if ok else ":material/close:",
                         color="green" if ok else "red")
            st.progress(float(first["diem"]), text=score_text(key, float(first["diem"])))
            for row in top.iloc[1:].itertuples():
                st.caption(f"{dc.crop_name(row.cay_trong)}: {score_text(key, float(row.diem))}")
    votes = pd.Series([top.iloc[0]["cay_trong"] for top, _ in preds.values()]).value_counts()
    if len(votes) == 1:
        st.markdown(f"**Cả {len(preds)} mô hình cùng chọn {dc.crop_name(votes.index[0])}.**")
    else:
        st.markdown("**Các mô hình chọn khác nhau:** "
                    + ", ".join(f"{dc.crop_name(c)} ({n}/{len(preds)})" for c, n in votes.items()) + ".")


def basis(run: dc.DemoRun, key: str, sample: dict, top: pd.DataFrame) -> None:
    """Gợi ý của một mô hình dựa vào đâu."""
    if key == "KNN_final":
        nb = dc.neighbors(run, sample)
        st.markdown(f"**{len(nb)} mẫu gần nhất bỏ phiếu, xếp từ gần đến xa**")
        st.html(votes_html(nb, dict(zip(top["cay_trong"], CROP_COLORS))))
        with st.expander(f"Xem chi tiết {len(nb)} mẫu gần nhất"):
            table(["Cây trồng", "Khoảng cách", *(dc.FEATURE_INFO[f][0] for f in dc.FEATURES)],
                  [[crop_cell(r["label"]), vn(r["khoang_cach"], 3, trim=False), *(vn(r[f]) for f in dc.FEATURES)]
                   for _, r in nb.iterrows()])
    elif key == "GaussianNB":
        st.markdown("Mô hình so 7 chỉ số với mức trung bình và độ dao động của từng cây. "
                    "Điểm của các cây cộng lại bằng 100%, đây không phải khả năng trồng thành công.")
    elif key == "DecisionTree":
        path = dc.tree_path(get_model(run.name, key), sample)
        st.markdown(f"Mô hình hỏi lần lượt {len(path)} câu để loại dần các cây. "
                    "Điểm là tỷ lệ mẫu train của cây đó trong nhóm còn lại sau câu cuối.")
        with st.expander("Xem các câu hỏi"):
            table(["Câu hỏi", "Trả lời"], [[f"{escape(name)} lớn hơn {vn(limit)}?", "Có" if yes else "Không"]
                                           for name, limit, yes in path])
    else:
        st.markdown("200 cây quyết định cùng bỏ phiếu. Mỗi cây học trên các mẫu rút ngẫu nhiên nên khác nhau.")


def predict_all(run: dc.DemoRun, sample: dict) -> dict:
    """Chạy các mô hình đang chọn cho một mẫu: {mô hình: (các cây có điểm, ghi chú)}."""
    out = {}
    for key in (k for k in dc.MODEL_NAMES if k in st.session_state["models"]):
        top, notes = dc.recommend(run, sample, model=get_model(run.name, key))
        if key != "KNN_final" and top["diem"].iloc[0] > top["diem"].iloc[1]:
            notes = [n for n in notes if "đồng điểm" not in n]  # đồng điểm ở các hạng dưới không đáng cảnh báo
        out[key] = (top[top["diem"] >= 0.005], notes)  # bỏ cây có điểm hiển thị bằng 0
    return out


for key in ("result", "test_record"):
    st.session_state.setdefault(key, None)
for key in ("models", "last_models"):
    st.session_state.setdefault(key, ["KNN_final"])

RUN = {name: get_run(name) for name in ("A", "B")}
F1 = {name: dc.f1_table(run) for name, run in RUN.items()}

st.html(
    """
<div class="page-head">
  <span class="leaf">🌾</span>
  <div><h1>Khuyến nghị cây trồng bằng KNN</h1>
  <p>Nhập 7 chỉ số đất và khí hậu, nhận gợi ý cây trồng phù hợp.</p></div>
</div>
"""
)

tab_rec, tab_data, tab_model, tab_result = st.tabs([
    ":material/eco: Gợi ý cây trồng", ":material/table_chart: Dữ liệu",
    ":material/hub: Mô hình", ":material/insights: Kết quả"])

# ---------------------------------------------------------------- Tab 1: gợi ý
with tab_rec:
    with st.container(border=True, key="panel_inputs"):
        with st.container(horizontal=True, gap="small"):
            dataset = st.segmented_control(
                "Bộ dữ liệu", ["A", "B"], default="A", required=True, key="dataset",
                format_func=dc.DATASET_NAMES.get, on_change=switch_dataset)
            st.segmented_control(
                "Mô hình (chọn được nhiều)", list(dc.MODEL_NAMES), selection_mode="multi",
                key="models", format_func=dc.MODEL_NAMES.get, on_change=switch_models)
        run = RUN[dataset]
        with st.container(horizontal=True, gap="small"):
            st.button("Mẫu ví dụ", key="btn_ex", icon=":material/restart_alt:",
                      on_click=set_inputs, args=(EXAMPLE,), help="Cùng mẫu với báo cáo.")
            st.button("Mẫu thật từ tập test", key="btn_test", icon=":material/casino:",
                      on_click=fill_test, args=(run,),
                      help="Mẫu mô hình chưa học; chạy xong sẽ hiện cây thật để đối chiếu.")
            st.button("Ngẫu nhiên trong khoảng", key="btn_rand", icon=":material/shuffle:",
                      on_click=fill_uniform, args=(run,), help="Mỗi chỉ số lấy ngẫu nhiên trong khoảng của tập train.")
            st.button("Xóa hết", key="btn_clear", icon=":material/backspace:", type="tertiary",
                      on_click=set_inputs, args=(None,))
        with st.form("form_inputs", border=False):
            cols = [*st.columns(4), *st.columns(4)]  # hai hàng riêng để điện thoại giữ đúng thứ tự ô
            for i, f in enumerate(dc.FEATURES):
                low, high, step, fmt = LIMITS[f]
                lo_t, hi_t = run.bounds[f]
                cols[i].number_input(
                    dc.FEATURE_INFO[f][0], value=None, min_value=low, max_value=high, step=step, format=fmt,
                    icon=ICONS[f], key=f"in_{f}", placeholder=f"{vn(lo_t, 1)} – {vn(hi_t, 1)}")
            submitted = st.form_submit_button("Gợi ý cây trồng", type="primary", icon=":material/eco:",
                                              width="stretch", key="btn_run")

    if submitted:
        sample = current_inputs()
        missing = [dc.FEATURE_INFO[f][0] for f in dc.FEATURES if sample[f] is None]
        st.session_state["result"] = None
        if missing:
            st.error(f"Còn thiếu: {', '.join(missing)}.", icon=":material/error:")
        else:
            try:
                record = st.session_state["test_record"]
                st.session_state["result"] = {"sample": sample, "preds": predict_all(run, sample),
                                              "truth": record[1] if record and record[0] == sample else None}
            except ValueError as err:
                st.error(f"Chỉ số chưa hợp lệ: {err}", icon=":material/error:")

    result = st.session_state["result"]
    if result is not None:
        preds, truth = result["preds"], result["truth"]
        with st.container(border=True, key="panel_result"):
            if len(preds) == 1:
                [(key, (top, _))] = preds.items()
                st.subheader(f"Cây trồng được gợi ý · {dc.MODEL_NAMES[key]}", anchor=False)
                show_one(run, key, top)
                if truth:
                    ok = truth == top.iloc[0]["cay_trong"]
                    msg = f"Cây thật của mẫu test: **{dc.crop_name(truth)}**. Mô hình dự đoán {'đúng' if ok else 'sai'}."
                    (st.success if ok else st.error)(msg, icon=":material/check_circle:" if ok else ":material/cancel:")
            else:
                st.subheader(f"{len(preds)} mô hình dự đoán cùng một mẫu", anchor=False)
                if truth:
                    st.info(f"Cây thật của mẫu test: **{dc.crop_name(truth)}**.", icon=":material/fact_check:")
                show_many(preds, truth)
            for note in dict.fromkeys(n for _, notes in preds.values() for n in notes):
                st.warning(note, icon=":material/warning:")
            if len(preds) == 1:
                basis(run, key, result["sample"], top)
            else:
                st.markdown("**Mỗi mô hình dựa vào đâu?**")
                for tab, (key, (top, _)) in zip(st.tabs([dc.MODEL_NAMES[k] for k in preds]), preds.items()):
                    with tab:
                        basis(run, key, result["sample"], top)
        if submitted:  # số lần chạy làm nội dung khác nhau, để trình duyệt cuộn lại ở mỗi lần bấm
            st.session_state["runs"] = st.session_state.get("runs", 0) + 1
            st.html(f"<script>/* {st.session_state['runs']} */ document.querySelector('.st-key-panel_result')"
                    "?.scrollIntoView({behavior: 'smooth', block: 'start'});</script>", unsafe_allow_javascript=True)

# ---------------------------------------------------------------- Tab 2: dữ liệu
with tab_data:
    a, b = RUN["A"], RUN["B"]
    raw = dc.read_result(b, "loc_bo_b.csv").set_index("chi_tieu")["goc"]
    n_b = b.data["label"].value_counts()
    with st.container(border=True, key="panel_sets"):
        st.subheader("Hai bộ dữ liệu", anchor=False)
        table(["", "Bộ A · Crop Recommendation", "Bộ B · Karnataka"], [
            ["Số mẫu", vn(len(a.data)), vn(len(b.data))],
            ["Số loại cây", str(a.data["label"].nunique()), f"{len(n_b)}, đều có trong A"],
            ["Mẫu mỗi cây", "100, bằng nhau", f"{vn(n_b.min())} – {vn(n_b.max())}, lệch nhau"],
            ["Nguồn", "GitHub, trùng mô tả với bộ trên Kaggle", "Kaggle, dữ liệu bán tổng hợp cho bang Karnataka, Ấn Độ"],
            ["Độ khó", "Dễ: các cây tách rõ", "Khó: nhiều cây chồng lấn"]], num_from=9)
    with st.container(border=True, key="panel_features"):
        st.subheader("7 chỉ số đầu vào", anchor=False)
        table(["Chỉ số", "Khoảng ở bộ A", "Khoảng ở bộ B"],
              [[dc.FEATURE_INFO[f][0], *(f"{vn(r.bounds[f][0])} – {vn(r.bounds[f][1])}" for r in (a, b))]
               for f in dc.FEATURES])
    with st.container(border=True, key="panel_clean"):
        st.subheader("Xử lý dữ liệu", anchor=False)
        steps([
            ("Chọn cây và cột", f"Bộ B gốc có {vn(int(raw['Số dòng']))} mẫu, {int(raw['Số cây'])} cây. Giữ {len(n_b)} cây "
                                f"có trong A và 7 chỉ số giống A, còn {vn(len(b.data))} mẫu."),
            ("Kiểm tra", "Ô thiếu, dòng trùng, giá trị không hợp lệ: cả hai bộ đều bằng 0."),
            ("Chia train và test", f"Tỷ lệ 80/20 theo từng cây. A: {vn(len(a.train_ids))} / {vn(len(a.test))}. "
                                   f"B: {vn(len(b.train_ids))} / {vn(len(b.test))}."),
            ("Chuẩn hóa MinMax", "Đưa 7 chỉ số về thang 0–1. Giá trị nhỏ nhất, lớn nhất chỉ lấy từ phần train."),
        ])
    with st.container(border=True, key="panel_overlap"):
        st.subheader("Vì sao bộ B khó hơn?", anchor=False)
        (ha, ta), (hb, tb) = dc.overlap_pairs(a), dc.overlap_pairs(b)
        st.markdown("Hai cây khó phân biệt khi khoảng giá trị của chúng giao nhau ở cả 7 chỉ số. "
                    f"Bộ A có **{ha}/{ta}** cặp cây như vậy, bộ B có **{hb}/{tb}** cặp.")
        left, right = st.columns(2)
        with left:
            st.markdown("**Bộ A:** ba cây nằm ở ba vùng riêng")
            scatter(a, ("rice", "cotton", "grapes"))
        with right:
            st.markdown("**Bộ B:** ba cây nằm chung một vùng")
            scatter(b, ("banana", "coconut", "papaya"))
        st.markdown("Hình chỉ vẽ 2 trong 7 chỉ số: K và N, hai chỉ số giúp phân biệt cây nhiều nhất trên bộ B. "
                    "Ba cây của bộ B giao nhau ở cả 5 chỉ số còn lại. Ba cây của bộ A chỉ cần K và N đã tách được.")
    with st.expander("Số mẫu của từng cây"):
        for name, r in RUN.items():
            counts = r.data["label"].value_counts()
            st.markdown(f"**Bộ {name}: {len(counts)} cây**")
            st.html('<div class="chips">' + "".join(
                f'<span class="chip" title="{escape(c)}">{escape(dc.crop_name(c))} · {vn(n)}</span>'
                for c, n in counts.items()) + "</div>")
    with st.expander("Vì sao không gộp hai bộ?"):
        rain = {n: r.data.loc[r.train_ids].query("label == 'rice'")["rainfall"].median() for n, r in RUN.items()}
        st.markdown(f"Cùng tên cây nhưng số liệu khác nhau: lượng mưa trung vị của lúa là **{vn(rain['A'], 1)} mm** ở A "
                    f"và **{vn(rain['B'], 1)} mm** ở B. Gộp lại sẽ trộn hai cách ghi, nên mỗi bộ có một mô hình riêng.")

# ---------------------------------------------------------------- Tab 3: mô hình
with tab_model:
    knn = RUN["A"].pipeline.named_steps["knn"]
    with st.container(border=True, key="panel_knn"):
        st.subheader("KNN dự đoán thế nào?", anchor=False)
        steps([("Chuẩn hóa", "Đưa 7 chỉ số về cùng thang 0–1."),
               ("Đo khoảng cách", "Cộng độ lệch của 7 chỉ số đến từng mẫu đã học (Manhattan)."),
               (f"Lấy {knn.n_neighbors} mẫu gần nhất", "Đây là các láng giềng."),
               ("Bỏ phiếu", "Mỗi mẫu một phiếu. Cây nhiều phiếu nhất được gợi ý.")])
    with st.container(border=True, key="panel_train"):
        st.subheader("Huấn luyện và đánh giá", anchor=False)
        steps([("Tập train 80%", "Chỉ phần này được dùng để học và chọn cấu hình."),
               ("Kiểm định chéo 5 fold", "Chia train thành 5 phần, lần lượt giữ một phần để chấm. Cấu hình được chọn theo điểm trung bình."),
               ("Huấn luyện lại", "Dùng cấu hình đã chọn, học trên toàn bộ tập train."),
               ("Tập test 20%", "Đánh giá bằng những mẫu không dùng để học.")])
        st.markdown("**Cấu hình KNN được chọn, dùng chung cho hai bộ**")
        with st.container(horizontal=True):
            st.metric("Số láng giềng k", knn.n_neighbors, border=True)
            st.metric("Khoảng cách", knn.metric.capitalize(), border=True)
            st.metric("Chuẩn hóa", "MinMax", border=True)
            st.metric("Bỏ phiếu", "Đồng đều", border=True)
    with st.container(border=True, key="panel_models"):
        st.subheader("Bốn mô hình được so sánh", anchor=False)
        table(["Mô hình", "Cách dự đoán", "Điểm mạnh", "Điểm yếu"], [
            ["KNN", "15 mẫu gần nhất bỏ phiếu", "Chỉ ra được các mẫu làm căn cứ", "Khó phân biệt các cây chồng lấn"],
            ["Gaussian NB", "So với trung bình và độ dao động của từng cây", "Đơn giản, nhanh; dùng làm mốc so sánh", "Kém khi dữ liệu lệch khỏi phân bố chuẩn"],
            ["Decision Tree", "Chuỗi câu hỏi theo ngưỡng, tối đa 10 tầng", "Đọc được từng bước quyết định", "Dễ bám theo chi tiết riêng của tập train"],
            ["Random Forest", "Gộp kết quả của 200 cây quyết định khác nhau", "Chính xác nhất trên bộ B", "Khó giải thích từng dự đoán"]],
            num_from=9, main=0)
    k_curve = {n: dc.curve_by_k(r) for n, r in RUN.items()}
    with st.expander("Vì sao chọn k = 15?"):
        for col, (name, d) in zip(st.columns(2), k_curve.items()):
            with col:
                st.markdown(f"**Bộ {name}: F1 macro theo k**")
                line_chart(d, "k", mark=knn.n_neighbors)
        both = sum(d.set_index("x") for d in k_curve.values()) / 2
        ks = [5, 11, 15, 21]
        table(["k", "Kiểm định, trung bình hai bộ (%)", "Chênh train – kiểm định (điểm)"],
              [[str(k), pct(both.at[k, "kiem_dinh"]), pct(both.at[k, "train"] - both.at[k, "kiem_dinh"])] for k in ks],
              main=ks.index(15))
        st.markdown("k = 5, 11 và 15 gần như ngang điểm. Nhóm chọn k = 15 vì điểm train và điểm kiểm định sát nhau nhất. "
                    "Từ k = 21, điểm kiểm định giảm.")
    with st.expander("Tối ưu KNN được bao nhiêu?"):
        t = dc.read_result(RUN["B"], "knn_truoc_sau_khac_phuc.csv").set_index(["buoc", "bo"])["cv_f1"] * 100
        first, last = "Ban đầu", "Sau khắc phục quá khớp"  # tên bước ghi trong tệp CSV
        table(["Cấu hình", "Bộ A (%)", "Bộ B (%)"], [
            ["Ban đầu: k = 5, Euclidean, StandardScaler", pct(t[first, "A"]), pct(t[first, "B"])],
            ["Được chọn: k = 15, Manhattan, MinMax", pct(t[last, "A"]), pct(t[last, "B"])],
            ["Mức tăng (điểm)", *(f"+{pct(t[last, n] - t[first, n])}" for n in "AB")]], main=1)
        st.markdown("Điểm là F1 macro kiểm định chéo. Mức tăng chủ yếu nhờ Manhattan và MinMax.")

# ---------------------------------------------------------------- Tab 4: kết quả
with tab_result:
    with st.container(border=True, key="panel_metrics"):
        st.subheader("KNN trên tập test", anchor=False)
        with st.container(horizontal=True):
            for name in "AB":
                row = F1[name].iloc[0]
                right = int((RUN[name].test["true_label"] == RUN[name].test["pred_KNN_final"]).sum())
                st.metric(f"Bộ {name} · F1 macro", f"{pct(row['test'])}%", border=True)
                st.metric(f"Bộ {name} · dự đoán đúng", f"{vn(right)}/{vn(len(RUN[name].test))}", border=True)
        st.markdown("F1 macro là trung bình F1 của mọi cây, cây ít mẫu được tính ngang cây nhiều mẫu.")
    with st.container(border=True, key="panel_compare"):
        st.subheader("So sánh bốn mô hình", anchor=False)
        for col, name in zip(st.columns(2, gap="large"), "AB"):
            with col:
                st.markdown(f"**Bộ {name}: F1 macro trên tập test (%)**")
                bars(F1[name]["mo_hinh"].tolist(), F1[name]["test"].tolist())
        st.markdown("**F1 macro (%) qua từng bước**")
        rows = [[m, *(pct(F1[n].at[i, c]) for n in "AB" for c in ("train", "kiem_dinh", "test"))]
                for i, m in enumerate(F1["A"]["mo_hinh"])]
        table(["Mô hình", "A · Train", "A · Kiểm định", "A · Test", "B · Train", "B · Kiểm định", "B · Test"], rows, main=0)
        st.markdown("Train và kiểm định: trung bình 5 fold trên tập train. Test: tập để riêng.")
    with st.container(border=True, key="panel_findings"):
        st.subheader("Rút ra", anchor=False)
        gap = F1["B"].at[0, "test"] - F1["B"].at[1, "test"]
        st.markdown(f"""
- **Bộ A:** cả bốn mô hình trên 96%, vì các cây tách rõ.
- **Bộ B:** Random Forest cao nhất ({pct(F1['B'].at[3, 'test'])}%). KNN cao hơn Gaussian NB {pct(gap)} điểm phần trăm.
- **Đề tài dùng KNN** vì đây là phương pháp nghiên cứu chính và mỗi gợi ý chỉ ra được 15 mẫu làm căn cứ.
- **Giới hạn:** dữ liệu chưa phải số đo thực địa và không đại diện cho Việt Nam. Số phiếu không phải xác suất trồng thành công.
""")
    with st.expander("KNN hay nhầm cây nào?"):
        for col, name in zip(st.columns(2, gap="large"), "AB"):
            c = dc.confusion(RUN[name])
            c = c[c["that"] != c["doan"]].nlargest(5, "so_mau")
            c = c[c["so_mau"] > 1] if name == "A" else c
            with col:
                st.markdown(f"**Bộ {name}**")
                table(["Cây thật", "Bị đoán thành", "Số mẫu"],
                      [[crop_cell(r.that), crop_cell(r.doan), str(r.so_mau)] for r in c.itertuples()], num_from=2)
        pick = st.segmented_control("Ma trận nhầm lẫn", ["A", "B"], default="B", required=True, key="cm_set",
                                    format_func=lambda n: f"Bộ {n}")
        st.markdown("Hàng là cây thật, cột là cây dự đoán. Ô xanh trên đường chéo là đúng, ô cam là nhầm.")
        confusion_chart(RUN[pick])
    with st.expander("Thêm dữ liệu thì KNN có tốt hơn không? (đường cong học tập)"):
        for col, name in zip(st.columns(2), "AB"):
            with col:
                st.markdown(f"**Bộ {name}: F1 macro theo số mẫu dùng để học**")
                line_chart(dc.curve_by_size(RUN[name]), "Số mẫu")
        st.markdown(f"Trên bộ B, điểm kiểm định vẫn tăng khi thêm mẫu. Điểm train cũng chỉ đạt {pct(F1['B'].at[0, 'train'])}%, "
                    "nên cần thêm cả chỉ số mới như loại đất, mùa vụ.")

st.html('<div class="foot">Nhóm 08 · Đề tài môn Học máy · ICTU 2026</div>')
