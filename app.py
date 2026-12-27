"""Ứng dụng minh họa khuyến nghị cây trồng bằng KNN (nhóm 08).

Chạy:  streamlit run app.py
Ứng dụng chỉ nạp mô hình đã lưu trong outputs/crop_{a,b}_09/knn_crop.joblib, không huấn luyện lại.
Màu và font ở .streamlit/config.toml (phong cách sổ tay nông trại); CSS dưới đây chỉ thêm nền thẻ.
"""
from html import escape
from time import perf_counter

import numpy as np
import streamlit as st

import demo_core as dc

st.set_page_config(page_title="Khuyến nghị cây trồng · Nhóm 08", page_icon="🌾", layout="wide")

# Nền sáng và bóng nhẹ cho các khung (container có key panel_* / card_*), thẻ gợi ý chính viền vàng.
st.html(
    """
<style>
[class*="st-key-panel_"], [class*="st-key-card_"] {
  background: #fffdf7;
  box-shadow: 0 1px 2px rgba(61,50,38,.05), 0 8px 24px rgba(61,50,38,.06);}
.st-key-card_0 {background: #fffaea; border-color: #d9a521 !important;}
.st-key-panel_result {scroll-margin-top: 70px;}
.crop-icon {font-size: 52px; line-height: 1.1; margin: 0;}
.page-head {display: flex; align-items: center; gap: 14px; padding: 18px 22px; margin-bottom: 6px;
  border-radius: 14px; background: linear-gradient(100deg, #eef3e2 0%, #f7efd9 100%);
  border: 1px solid #ddd0b4;}
.page-head .leaf {font-size: 40px;}
.page-head h1 {font-family: 'Lora', serif; font-size: 1.9rem; margin: 0; color: #3d3226;}
.page-head p {margin: 2px 0 0; color: #6b5a45;}
.chips {display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px;}
.chip {background: #fffdf7; border: 1px solid #ddd0b4; border-radius: 999px; padding: 3px 12px;
  font-size: .85rem; color: #5a4630; white-space: nowrap;}
.steps {display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px;}
.steps div {background: #faf6ec; border: 1px dashed #ddd0b4; border-radius: 12px; padding: 14px 16px; color: #6b5a45;}
.steps b {display: block; color: #3d3226; margin-bottom: 2px;}
.votes {display: flex; flex-wrap: wrap; gap: 8px; margin: 4px 0 10px;}
.votes span {width: 42px; height: 42px; border-radius: 50%; border: 3px solid; background: #fffdf7;
  display: grid; place-items: center; font-size: 20px;}
.legend {display: flex; flex-wrap: wrap; gap: 6px 18px; color: #5a4630; font-size: .9rem;}
.legend i {display: inline-block; width: 11px; height: 11px; border-radius: 50%; margin-right: 6px;}
.row {display: grid; grid-template-columns: 130px 1fr 150px; gap: 14px; align-items: center;
  padding: 7px 0; color: #3d3226; font-size: .93rem;}
.row small {color: #6b5a45;}
.track {position: relative; height: 10px; border-radius: 5px; background: #efe6d2;}
.track .band {position: absolute; top: 0; bottom: 0; border-radius: 5px; background: #a9c08f;}
.track .dot {position: absolute; top: 50%; width: 16px; height: 16px; border-radius: 50%;
  transform: translate(-50%, -50%); background: #3d3226; border: 2px solid #fffdf7;}
.track .bar {position: absolute; left: 0; top: 0; bottom: 0; border-radius: 0 4px 4px 0;}
.foot {text-align: center; color: #6b5a45; font-size: .85rem; padding: 10px 0;}
@media (max-width: 640px) {
  .steps {grid-template-columns: 1fr;}
  .page-head .leaf {display: none;}
  .page-head h1 {font-size: 1.5rem;}
  .row {grid-template-columns: 1fr auto; gap: 6px 10px;}
  .row .track {grid-column: 1 / -1; grid-row: 2;}}
</style>
"""
)


@st.cache_resource(show_spinner="Đang nạp mô hình đã lưu…")
def get_run(name: str) -> dc.DemoRun:
    return dc.load_run(name)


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


CROP_COLORS = ["#3f6b28", "#e39a2d", "#4a6fc0"]  # màu viền phiếu theo thứ tự ba cây được gợi ý
OTHER_COLOR = "#a89b86"


def vn(value: float, digits: int = 2) -> str:
    """Số kiểu Việt Nam: dấu phẩy thập phân, bỏ số 0 thừa."""
    text = f"{value:.{digits}f}"
    return (text.rstrip("0").rstrip(".") if "." in text else text).replace(".", ",")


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


def predict(run: dc.DemoRun, sample: dict) -> dict:
    """Chạy mô hình đã lưu cho một mẫu; trả về mọi thứ phần kết quả cần hiển thị."""
    start = perf_counter()
    top3, notes = dc.recommend(run, sample)
    nb = dc.neighbors(run, sample)
    record = st.session_state.get("test_record")
    return {"sample": sample, "top3": top3, "notes": notes, "neighbors": nb,
            "ms": 1000 * (perf_counter() - start),
            "truth": record[1] if record and record[0] == sample else None}


def votes_html(nb, colors: dict) -> str:
    dots = "".join(
        f'<span style="border-color:{colors.get(r.label, OTHER_COLOR)}" '
        f'title="Láng giềng {i}: {escape(dc.crop_name(r.label))}, khoảng cách {vn(r.khoang_cach, 4)}">'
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


def ranges_html(run: dc.DemoRun, sample: dict, crop: str) -> str:
    rows = []
    for f, (low, high) in dc.crop_ranges(run, crop).iterrows():
        lo_t, hi_t = run.bounds[f]
        pos = lambda v: 100 * min(max((v - lo_t) / (hi_t - lo_t), 0), 1)
        inside = low <= sample[f] <= high
        status = "✓ trong khoảng" if inside else ("↓ thấp hơn" if sample[f] < low else "↑ cao hơn")
        rows.append(
            f'<div class="row"><span>{dc.FEATURE_INFO[f][0]}</span>'
            f'<div class="track" title="Khoảng trong tập train: {vn(lo_t)} – {vn(hi_t)}">'
            f'<div class="band" style="left:{pos(low):.1f}%;width:{max(pos(high) - pos(low), 1):.1f}%"></div>'
            f'<div class="dot" style="left:{pos(sample[f]):.1f}%"></div></div>'
            f'<span><b>{vn(sample[f])}</b> {status}<br><small>{vn(low)} – {vn(high)}</small></span></div>')
    return "".join(rows)


for key in ("result", "test_record"):
    st.session_state.setdefault(key, None)

# ---------------------------------------------------------------- Đầu trang
st.html(
    """
<div class="page-head">
  <span class="leaf">🌾</span>
  <div><h1>Khuyến nghị cây trồng</h1>
  <p>Nhập chỉ số đất và khí hậu; mô hình K-Nearest Neighbors tìm các mẫu gần nhất và gợi ý cây trồng phù hợp.</p>
  <div class="chips"><span class="chip">7 chỉ số đầu vào</span><span class="chip">15 láng giềng bỏ phiếu</span>
  <span class="chip">Gợi ý tối đa 3 cây</span></div></div>
</div>
"""
)

with st.container(horizontal=True, vertical_alignment="bottom", gap="medium"):
    dataset = st.segmented_control(
        "Bộ dữ liệu", ["A", "B"], default="A", required=True, key="dataset",
        format_func=dc.DATASET_NAMES.get, on_change=switch_dataset,
    )
    run = get_run(dataset)
    n_rows = f"{len(run.data):,}".replace(",", ".")
    st.caption(f"{n_rows} mẫu · {len(run.bundle['classes'])} loại cây · hai bộ dùng chung cấu hình KNN, huấn luyện riêng")

tab_rec, tab_model, tab_data = st.tabs([":material/eco: Gợi ý cây trồng", ":material/insights: Thông tin mô hình",
                                        ":material/potted_plant: Cây trồng trong dữ liệu"])

# ---------------------------------------------------------------- Tab 1: gợi ý
with tab_rec:
    with st.container(border=True, key="panel_inputs"):
        st.subheader("Chỉ số đất và khí hậu", anchor=False)
        st.caption("Tự nhập bảy chỉ số, hoặc lấy nhanh một mẫu có sẵn rồi bấm **Gợi ý cây trồng**.")
        with st.container(horizontal=True, gap="small"):
            st.button("Mẫu thật từ tập test", key="btn_test", icon=":material/casino:",
                      on_click=fill_test, args=(run,),
                      help="Lấy ngẫu nhiên một bản ghi test mà mô hình chưa học; nhãn thật hiện sau khi chạy để đối chiếu.")
            st.button("Ngẫu nhiên trong khoảng", key="btn_rand", icon=":material/shuffle:",
                      on_click=fill_uniform, args=(run,),
                      help="Sinh từng chỉ số ngẫu nhiên trong khoảng min–max của train. Tổ hợp có thể không giống cây nào.")
            st.button("Mẫu ví dụ", key="btn_ex", icon=":material/restart_alt:",
                      on_click=set_inputs, args=(EXAMPLE,),
                      help="N=85, P=40, K=40, 26 °C, 80%, pH 6,5, 200 mm – cùng mẫu với notebook.")
            st.button("Xóa hết", key="btn_clear", icon=":material/backspace:", type="tertiary",
                      on_click=set_inputs, args=(None,))
        with st.form("form_inputs", border=False):
            cols = [*st.columns(4), *st.columns(4)]  # hai hàng riêng để điện thoại giữ đúng thứ tự ô
            for i, f in enumerate(dc.FEATURES):
                low, high, step, fmt = LIMITS[f]
                name, hint = dc.FEATURE_INFO[f]
                lo_t, hi_t = run.bounds[f]
                cols[i].number_input(
                    name, value=None, min_value=low, max_value=high, step=step, format=fmt, icon=ICONS[f],
                    key=f"in_{f}", placeholder=f"{vn(lo_t, 1)} – {vn(hi_t, 1)}",
                    help=f"{hint}. Khoảng trong train: {lo_t:g} – {hi_t:g}.",
                )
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
                st.session_state["result"] = predict(run, sample)
            except ValueError as err:
                st.error(f"Chỉ số chưa hợp lệ: {err}", icon=":material/error:")

    result = st.session_state["result"]
    if result is None:
        with st.container(border=True, key="panel_empty"):
            if st.session_state["test_record"]:
                st.info("Đã lấy một bản ghi trong tập test. Bấm **Gợi ý cây trồng** để chạy mô hình rồi so với nhãn thật.",
                        icon=":material/casino:")
            st.subheader("Cách dùng", anchor=False)
            st.html('<div class="steps"><div><b>1. Chọn bộ dữ liệu</b>Mỗi bộ có một mô hình KNN riêng.</div>'
                    '<div><b>2. Nhập bảy chỉ số</b>Tự nhập, hoặc lấy mẫu bằng các nút phía trên.</div>'
                    '<div><b>3. Bấm Gợi ý cây trồng</b>Kết quả và các láng giềng làm căn cứ hiện tại đây.</div></div>')
    else:
        top3, nb, sample = result["top3"], result["neighbors"], result["sample"]
        voted = top3[top3["diem"] > 0]
        colors = dict(zip(voted["cay_trong"], CROP_COLORS))
        with st.container(border=True, key="panel_result"):
            st.subheader("Cây trồng được gợi ý", anchor=False)
            st.caption(f"Tối đa 3 cây được bỏ phiếu nhiều nhất trong {len(nb)} láng giềng gần nhất. "
                       "Chỉ hiện cây có phiếu.")
            cards = st.columns(3)
            for rank, (col, row) in enumerate(zip(cards, voted.itertuples())):
                vi, icon = dc.CROP_VI.get(row.cay_trong, (row.cay_trong, "🌱"))
                with col.container(border=True, key=f"card_{rank}", height="stretch"):
                    st.html(f'<p class="crop-icon">{icon}</p>')
                    st.markdown(f"#### {escape(vi)}")
                    if rank == 0:
                        st.badge("Phù hợp nhất", icon=":material/star:", color="orange")
                    else:
                        st.badge(f"Hạng {rank + 1}", color="gray")
                    votes = round(float(row.diem) * len(nb))
                    st.progress(float(row.diem), text=f"{votes}/{len(nb)} láng giềng bỏ phiếu")

            truth = result["truth"]
            if truth:
                ok = truth == top3.iloc[0]["cay_trong"]
                msg = f"Nhãn thật của bản ghi test: **{dc.crop_name(truth)}** — mô hình dự đoán {'đúng' if ok else 'sai'}."
                if ok:
                    st.success(msg, icon=":material/check_circle:")
                else:
                    st.error(msg, icon=":material/cancel:")
            for note in result["notes"]:
                st.warning(note, icon=":material/warning:")
            st.caption(f"Mô hình bộ {dataset} so mẫu này với {len(run.train_ids):,} mẫu train".replace(",", ".")
                       + f" trong {vn(result['ms'], 0)} ms.")

        with st.container(border=True, key="panel_votes"):
            st.subheader("Các láng giềng bỏ phiếu thế nào?", anchor=False)
            st.caption("Mỗi vòng tròn là một mẫu train, xếp từ gần nhất đến xa nhất. Mỗi mẫu có một phiếu.")
            st.html(votes_html(nb, colors))

        if submitted:  # số lần chạy làm nội dung khác nhau, để trình duyệt cuộn lại ở mỗi lần bấm
            st.session_state["runs"] = st.session_state.get("runs", 0) + 1
            st.html(f"<script>/* {st.session_state['runs']} */ document.querySelector('.st-key-panel_result')"
                    "?.scrollIntoView({behavior: 'smooth', block: 'start'});</script>", unsafe_allow_javascript=True)

        best = voted.iloc[0]["cay_trong"]
        with st.container(border=True, key="panel_ranges"):
            st.subheader(f"So với các mẫu {dc.CROP_VI.get(best, (best, ''))[0]} trong tập train", anchor=False)
            st.caption("Dải xanh là khoảng chứa 90% số mẫu của cây này, chấm đậm là giá trị bạn nhập. "
                       "Phần này để tham khảo; KNN chọn cây theo khoảng cách đến các láng giềng.")
            st.html(ranges_html(run, sample, best))

        with st.container(border=True, key="panel_neighbors"):
            st.subheader("Láng giềng gần nhất trong tập train", anchor=False)
            show = nb.reset_index(drop=True)
            show["label"] = show["label"].map(dc.crop_name)
            show = show[["label", "khoang_cach", *dc.FEATURES]].rename(
                columns={"label": "Cây trồng", "khoang_cach": "Khoảng cách",
                         **{f: dc.FEATURE_INFO[f][0] for f in dc.FEATURES}})
            st.dataframe(
                show, hide_index=True,
                column_config={"Cây trồng": st.column_config.TextColumn(width="medium"),
                               "Khoảng cách": st.column_config.NumberColumn(format="%.4f")},
            )

# ---------------------------------------------------------------- Tab 2: thông tin mô hình
with tab_model:
    knn = run.pipeline.named_steps["knn"]
    scale = run.pipeline.named_steps["scale"]
    scale_name = "Giữ thang gốc" if isinstance(scale, str) else type(scale).__name__

    with st.container(border=True, key="panel_config"):
        st.subheader(f"Cấu hình KNN · bộ {dataset}", anchor=False)
        with st.container(horizontal=True):
            st.metric("Số láng giềng k", knn.n_neighbors, border=True)
            st.metric("Khoảng cách", knn.metric.capitalize(), border=True)
            st.metric("Trọng số phiếu", knn.weights, border=True)
            st.metric("Thang đo", scale_name, border=True)

    m = dc.metrics_table(run)
    knn_row = m.iloc[0]
    cv = run.comparison.set_index("model").loc["KNN_final"]
    with st.container(border=True, key="panel_metrics"):
        st.subheader("Kết quả đã lưu (lần chạy 09)", anchor=False)
        with st.container(horizontal=True):
            st.metric("F1 macro kiểm định chéo", f"{100 * cv['cv_f1_macro']:.2f}%", border=True,
                      help=f"Trung bình 5 fold trên train, SD = {100 * cv['cv_f1_sd']:.2f}%")
            st.metric("F1 macro test", f"{knn_row['F1 test']:.2f}%", border=True)
            st.metric("Accuracy test", f"{knn_row['Accuracy test']:.2f}%", border=True)
            st.metric("Số mẫu test", f"{len(run.test)}", border=True)
        st.markdown("**F1 macro trên tập test của bốn mô hình (%)**")
        st.html("".join(
            f'<div class="row"><span>{r["Mô hình"].split(" (")[0]}</span><div class="track">'
            f'<div class="bar" style="width:{r["F1 test"]:.2f}%;background:{"#4f7a34" if i == 0 else "#b9ab90"}"></div></div>'
            f'<b>{f"{r['F1 test']:.2f}".replace(".", ",")}</b></div>'
            for i, r in m.iterrows()))
        st.dataframe(
            m, hide_index=True,
            column_config={c: st.column_config.NumberColumn(format="%.2f%%")
                           for c in ("F1 train", "Accuracy test", "Precision test", "Recall test", "F1 test")},
        )
        nb_f1 = 100 * run.comparison.set_index("model").at["GaussianNB", "test_f1_macro"]
        verdict = "cao hơn" if knn_row["F1 test"] > nb_f1 else "thấp hơn"
        st.caption(f"Trên bộ {dataset}, F1 test của KNN {verdict} Gaussian NB (mô hình cơ sở) "
                   f"{vn(abs(knn_row['F1 test'] - nb_f1))} điểm phần trăm. Precision, recall và F1 lấy trung bình macro. "
                   "KNN được dùng cho demo vì có thể giải thích dự đoán qua các láng giềng cụ thể.")

    with st.container(border=True, key="panel_guide"):
        st.subheader("Cách đọc kết quả", anchor=False)
        st.markdown(
            """
- **Số phiếu** cho biết bao nhiêu láng giềng gần nhất thuộc về mỗi cây, ví dụ 9/15.
  Con số này *không phải* xác suất canh tác thành công. Chỉ cây có phiếu mới được hiện.
- **Mẫu thật từ tập test** là bản ghi mô hình chưa học, nên có thể so dự đoán với nhãn thật.
- **Ngẫu nhiên trong khoảng** sinh từng chỉ số độc lập; tổ hợp có thể không giống cây nào,
  khi đó gợi ý chỉ phản ánh mẫu train gần nhất.
- **Giới hạn:** bộ A không ghi địa điểm, mùa vụ và đơn vị đo N, P, K; bộ B là dữ liệu bán tổng hợp
  cho bang Karnataka, Ấn Độ. Không bộ nào đại diện cho điều kiện Việt Nam. Kết quả chỉ minh họa phương pháp, cần chuyên gia nông nghiệp kiểm chứng trước khi áp dụng.
"""
        )

# ---------------------------------------------------------------- Tab 3: cây trồng trong dữ liệu
with tab_data:
    with st.container(border=True, key="panel_crops"):
        counts = run.data["label"].value_counts()
        st.subheader(f"{len(counts)} loại cây trong bộ {dataset}", anchor=False)
        st.caption("Mô hình chỉ gợi ý được các cây dưới đây. Số bên cạnh là số mẫu của mỗi cây.")
        names = sorted(counts.index, key=lambda c: dc.CROP_VI.get(c, (c, ""))[0])
        st.html('<div class="chips">' + "".join(
            f'<span class="chip" title="{escape(c)}">{escape(dc.crop_name(c))} · {counts[c]:,}</span>'.replace(",", ".")
            for c in names) + "</div>")

st.html('<div class="foot">Nhóm 08 · Đề tài môn Học máy · ICTU 2026. Kết quả chỉ minh họa phương pháp.</div>')
