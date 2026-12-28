# Báo cáo nhom08ML và chuẩn bị thi

- **Cập nhật:** 24/12/2026 (Claude Code). Báo cáo hiện hành: `baocaoML-v1.docx/.pdf`. **AI giữ:** chưa ai.
- **Hạn:** thi kết thúc 28/12/2026. KT1–KT3 đã xong; tiêu chí còn lại là mục IV của `tieuchicham.docx`.

## Trạng thái
Đã chốt bản in `nhom08ML.docx` và `nhom08ML.pdf` theo lần 09. PDF 83 trang, Mở đầu riêng một trang số La Mã, Chương 1 đến Kết luận tr. 1–67, 13 tài liệu tham khảo tr. 68 và phụ lục A–C tr. 69–72. Bản trước khi chốt ở `backups/chot_in_20261223_231906/` (hai tệp tên nhom08ML).

## Quyết định người dùng đã chốt
- Hai bộ chạy riêng: A (`data/crop_data1.csv`, 2.200 mẫu, 22 cây) và B (`data/karnataka_crop_dataset_V2.csv`, lấy 18 cây chung với A, 9.940 mẫu; bán tổng hợp theo mô tả tác giả). Giữ 7 đầu vào.
- Mỗi mô hình một cấu hình chung cho A và B, chọn bằng F1 macro kiểm định chéo trung bình hai bộ.
- KNN chọn theo quy tắc. Ngưỡng 0,1 do Claude đặt khi áp dụng: trong 72 cấu hình (phiếu đều, k > 1), giữ các cấu hình kém mức cao nhất không quá 0,1 điểm phần trăm, rồi lấy chênh lệch train–kiểm định nhỏ nhất. Kết quả: k = 15, Manhattan, MinMaxScaler, KD-Tree.
- Bố cục Chương 2–3 theo bảng E của danh sách lỗi (duyệt 23/12). Lề và giãn dòng giữ như hiện tại: trái 3 cm, trên và dưới 2 cm, giãn 1,5.
- Người dùng giữ nguyên tên Chương 3. Áp dụng các đề xuất còn lại với lựa chọn 1A–4A và 5B. Bỏ giả thuyết về đóng góp ngang nhau sau StandardScaler, dùng kết quả thực nghiệm ở Bảng 3.18 (Bảng 3.19 cũ đã bỏ ở `baocaoML-v1`).
- Không nhắc lại hai việc: minh chứng đóng góp, hỏi giảng viên về gộp hay tách hai bộ.

## Số chính (F1 macro, %)
| Mô hình | A: kiểm định chéo | A: test | B: kiểm định chéo | B: test |
|---|---|---|---|---|
| KNN | 97,50 ± 0,95 | 98,16 (432/440) | 78,53 ± 2,14 | 80,67 (1.658/1.988) |
| Gaussian NB | 99,37 ± 0,45 | 99,54 | 76,66 ± 1,17 | 77,08 |
| Decision Tree | 97,85 ± 0,51 | 96,39 | 85,93 ± 0,68 | 87,20 |
| Random Forest | 99,42 ± 0,40 | 99,32 | 87,34 ± 0,48 | 89,33 |

Số gốc: `outputs/crop_{a,b}_09/comparison.csv` và `bon_chi_so_train_cv_test.csv`.

## Điểm dễ viết sai
- **Chênh lệch train–kiểm định của KNN đến từ phiếu tự bầu.** Mỗi mẫu train là láng giềng gần nhất của chính nó, nên có sẵn 1/k phiếu đúng. Bỏ phiếu này, điểm train trên B còn 78,43%, sát điểm kiểm định 78,53% (`bo_tu_bau.csv`, Bảng 3.16).
- So với k = 5 cùng thang đo và khoảng cách, k = 15 làm F1 kiểm định của A giảm 0,56 điểm, của B tăng 0,52 điểm. Mức tăng so với cấu hình ban đầu chủ yếu nhờ Manhattan và MinMaxScaler.
- Cao nhất trong cả 162 cấu hình là k = 11 trọng số theo khoảng cách (88,47%), bị loại vì điểm train luôn 100%.
- Trên A, KNN kém Gaussian NB với p ≈ 0,031, nhưng mất ý nghĩa sau hiệu chỉnh Bonferroni.
- Trên B, chia fold theo huyện thì F1 của KNN còn 73,98%.

## Cách sửa và dựng lại
**Bản hiện hành sửa thẳng trên docx.** `backups/lan_09/bao_cao/dung.py` và `lam.sh` của lần 09 dựng ra bản trước khi sửa Chương 2–3, không chạy lại để lấy bản mới.

Bản làm việc ở `backups/lan_10_sua_c23/` (không nằm trong git, chỉ có trên máy này), bản sao mã ở `docs/scripts_bao_cao/nhom08ML/sua_c23/`:
- `nhom08ML.docx/.pdf`: bản trước khi sửa. `ml_b.docx/.pdf`: bản sau khi sửa, là bản trước đợt biên tập văn phong của Codex.
- `sua.py` (nội dung, bố cục, đánh lại số bảng và hình), `sua2.py` (sửa theo kiểm định độc lập), `dan_trang.py` (vị trí và cỡ hình, bảng). `lam.sh anh` chạy cả ba rồi cập nhật mục lục bằng Word, xuất PDF, kiểm trang. `to.py` đo khoảng trống cuối trang.
- `ve23.py`, `ve34.py`, `chup.py`: Hình 2.3, Hình 3.4 và ảnh chụp giao diện.

Lần sửa sau: chép `nhom08ML.docx` hiện hành ra làm bản nền mới rồi sửa thẳng. Sửa xong chạy `xuat.ps1` để cập nhật mục lục và `kiem_pdf.py` để kiểm (đóng Word trước). Trang in được căn sát, thêm một hai dòng có thể đẩy bảng sang trang sau, nên đo lại bằng `to.py`.

Demo: cấu hình `demo-crop` trong `.claude/launch.json` (cổng 8599), hoặc PowerShell (bản `streamlit` ghim 1.58.0 trong `requirements.txt`):

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Nếu chạy notebook: đặt `PYTHONUTF8=1`; đổi bộ bằng `DATA_MODE` (`nguon_a`/`nguon_b`), hiện để `nguon_b`; đổi `RUN_VERSION` để không ghi đè lần 09.

## Đã kiểm
- Một agent phản biện độc lập đối chiếu 715 giá trị, lệch 2, đã sửa. Bản cuối: 74/74 cụm số chính khớp CSV.
- Bản 23/12 sau khi sửa: một agent kiểm độc lập (chỉ đọc) tính lại các số mới, đều khớp; 6 lỗi vừa và 9 lỗi nhẹ về lập luận, trình bày đã xử lý.
- Mục lục 146/146 mục đúng trang; mọi "mục x.y" có đích; hình, bảng ở Chương 2–3 đều được nhắc trước khi xuất hiện; trích dẫn theo thứ tự [1]–[13].
- Demo mở thử trên trình duyệt với cả hai bộ, kết quả trùng notebook.

- Đợt rà trước in ngày 23/12 đã kiểm 146 dẫn trang và các bảng Phụ lục C, đối chiếu Bảng 3.10 với Prity và Mancer (nay là [3] và [4]), tính lại McNemar. Kết quả khớp.
- Bản in sau sửa đã kiểm 146/146 dẫn trang, số nguồn trong đoạn và bảng, 14 liên kết tài liệu và liên kết GitHub của nhóm. Đã xem các trang PDF bị ảnh hưởng và đối chiếu nội dung phụ lục với bản gốc.

## Chưa kiểm hoặc còn tồn
- T03 giữ nguyên lời văn và địa chỉ GitHub của nhóm. Người dùng sẽ cập nhật mã nguồn, kiểm tra bộ tệp khi nộp.
- Cuối Chương 3 (tr. 66) còn khoảng trống trước khi Kết luận bắt đầu ở trang mới. Bảng 3.11 đã nằm trọn tr. 48.
- Hình 3.14: bảng láng giềng trong ảnh chụp không hiện cột lượng mưa (đã ghi trong bài); đoạn nói về hình này đứng trước Hình 3.13 để hai hình nằm chung một trang.
- Cấu hình máy ở mục 3.1.2 lấy từ máy hiện tại, nhóm xác nhận khi đọc duyệt.
- Bảng B.1 ghi nhóm "rà soát, quyết định giữ hay bỏ từng đoạn": chỉ đúng khi người dùng đã đọc duyệt.
- Lần 09 do Claude chạy notebook. Khi người dùng tự chạy lại, sửa Bảng B.1 theo thực tế.

## Việc tiếp theo
**Dừng rà và sửa `nhom08ML` (23/12/2026).** Người dùng muốn tránh vòng lặp AI sửa mãi. Claude Code và Codex không mở thêm lượt rà; chỉ sửa khi người dùng đọc và chỉ ra chỗ cụ thể, gộp vào một lần.
- **Đã sửa xong ngày 24/12/2026 thành `baocaoML-v1.docx/.pdf`** (danh sách và nội dung từng chỗ: [danh-sach-sua-baocaoML-v1.md](da-xong/danh-sach-sua-baocaoML-v1.md)). `nhom08ML.*` giữ nguyên. Dựng lại bằng `sua_v1.py`, xuất bằng `xuat_rieng.ps1` (chạy được khi người dùng đang mở Word).
- Dàn trang kèm theo: Hình 3.2, 3.3 rộng 15 cm, chữ xen giữa Bảng 3.2 và hai hình; Hình 3.6, 3.12 thu còn 90%; tách đoạn giữa Bảng 3.19 và Hình 3.12; Hình 3.13 đặt ngay sau đoạn dẫn; chia lại cột Bảng 3.22.
- Đã kiểm: 145 dòng mục lục đúng trang, 26 hình và 35 bảng đều có dẫn, so với bản cũ chỉ mất sáu số của Bảng 3.19 đã bỏ.
- Hai đề xuất cũ ở mục 2.2.1 và 3.4.2: bỏ, trả lời miệng khi được hỏi.

1. Đã áp dụng [bảng đề xuất trước in](../ra_soat_20261223/de_xuat_truoc_in_nhom08ML.md) theo lựa chọn người dùng. Dừng biên tập, dùng PDF đã kiểm để in.
2. `README.md` gốc đã viết lại theo lần 09 (tài liệu bảo vệ, 22 mục). Đổi số trong báo cáo, demo hoặc notebook thì sửa cả README.
3. Người dùng tự chạy lại notebook, luyện vấn đáp, in báo cáo. Câu hỏi và gợi ý trả lời: `D:\TrueBrain\10-projects\crop-recommendation\notes\cau-hoi-van-dap-nhom08ml.md`.

## Lịch sử
- 23/12/2026, Claude Code: chạy lần 09, cập nhật demo, viết `nhom08ML`, phản biện và sửa, lập bàn giao này.
- 23/12/2026, Claude Code: rà lại Chương 2–3, lập danh sách lỗi, chưa sửa báo cáo.
- 23/12/2026, Claude Code: sửa 27 lỗi và áp dụng bố cục mới ở Chương 2–3, kiểm độc lập, xuất lại PDF, mở phiếu cho Codex.
- 23/12/2026, Codex: áp dụng 9 tên mục, 91 dòng câu văn và N01–N04, bổ sung Bảng B.1. Đã xuất PDF bằng Word, kiểm 146/146 dẫn trang, rà hình và bảng.
- 23/12/2026, Codex: rà nội dung, số liệu, văn phong và trình bày toàn bản 84 trang. Đã lập bảng trước in, giữ nguyên Word và PDF.
- 23/12/2026, Codex: đối chiếu trích dẫn của 20 tài liệu và rà phụ lục A–C. Đã cập nhật T03, thêm bảng giữ, gộp, bỏ và đối chiếu số mới. Giữ nguyên Word và PDF.
- 23/12/2026, Codex: áp dụng T01, T02, T04–T09, giữ T03 và phụ lục A–C. Rút còn 13 tài liệu, gắn lại liên kết Kaggle ở [13], xuất bằng Word và chốt PDF 83 trang.
- 23/12/2026, Claude Code: kiểm bản 83 trang của Codex (chỉ đọc): số liệu và trích dẫn đúng, dàn trang không lỗi. Đề xuất ba chỗ, chờ người dùng quyết: 2.2.1 trả lại lý do chọn 18 cây; 3.4.2 trả lại ý lượng mưa chi phối khoảng cách ở thang gốc; Bảng B.1 dòng Codex ghi thiếu phần đã sửa ở Chương 1, Kết luận và tài liệu tham khảo.
- 23/12/2026, Claude Code: viết lại `README.md` gốc theo lần 09, đối chiếu số với CSV và trang với PDF, chạy thử mã S0–S10 trên hai bộ. Ghim `streamlit==1.58.0`. Chưa chạy lại toàn bộ notebook. Bản cũ ở `backups/readme_20261223/`.
- 24/12/2026, Claude Code: tạo `.venv` mới ở gốc repo theo README, phiên bản thư viện trùng lần 09, S0–S10 và demo chạy đúng. `launch.json` trỏ sang `.venv` này.
- 24/12/2026, Claude Code: demo sửa hai tên cây cho đúng tên tiếng Việt: blackgram (*Vigna mungo*) "Đậu đen" → "Đậu mười", mothbeans (*Vigna aconitifolia*) "Đậu bướm" → "Đậu ô đầu". Ảnh demo trong báo cáo không có hai cây này nên không sửa báo cáo. Bản cũ ở `backups/demo_ten_cay_20261224/`.
- 24/12/2026, Claude Code: sửa một lần theo danh sách người dùng duyệt, lưu thành `baocaoML-v1.docx/.pdf` (83 trang). Bỏ Bảng 3.19 cũ, các bảng sau lùi một số. Cập nhật README mục 13 và số bảng.
- 24/12/2026, Claude Code: sửa thêm 7 chỗ câu chữ ở `baocaoML-v1` (tr. 24–25, 28, 30, 32, 51, 52, 55; mã ở mục 14 của `sua_v1.py`), phóng Hình 2.3. Mục lục và dẫn chiếu đã kiểm. **Bản in cuối, dừng rà.** Người dùng in màu cả quyển. Bản trước ở `backups/baocaoML_v1_truoc_7_cho/`.
- 24/12/2026, Claude Code: dọn repo theo yêu cầu người dùng, chuyển vào Thùng rác các tệp ngoài báo cáo, chương trình và notebook hiện hành: `outputs/crop_*_10`, zip lần 02 và 09, báo cáo cũ, `nhom08/`, ghi chú, hình và script của `nhom08m`. Giữ `backups/`, `outputs/crop_*_09`, zip lần 10. Mô hình demo nạp đúng, đủ các tệp nêu ở Phụ lục A.
- 25/12/2026, Claude Code: viết lại mục 4, 6, 7, 14 của `README.md` gốc theo yêu cầu người dùng: ví dụ tính tay cho KNN, Gaussian NB, Gini, Random Forest, F1, McNemar; thêm mục 6.4 về các bước huấn luyện. Báo cáo không đổi. Đã kiểm: một agent độc lập tính lại khoảng 300 giá trị, các lỗi tìm được đã sửa. McNemar so tỷ lệ đúng, không gắn với chênh lệch F1 macro.
- 26/12/2026, Claude Code: viết bài đọc cho người mới `docs/on-tap/hieu-do-an.html` + `.pdf` (hình: `ve_hinh.py`), hai lượt agent soát, đã sửa hết. Người dùng muốn hiểu bản chất, không cần kịch bản nói. Phát hiện: trang Kaggle của bộ A ghi dữ liệu "build by augmenting datasets of rainfall, climate and fertilizer data available for India"; báo cáo chưa nêu điều này ở mục 2.2.1. Báo cáo giữ nguyên.
- 26/12/2026, Claude Code: thêm phần 13 vào `docs/on-tap/hieu-do-an.html` và `.pdf`: câu hỏi dễ gặp suy ra từ bảng phân công (tr. v–vi), chia theo từng thành viên. Chú thích Hình 4 ghi rõ là đường cong kiểm định.
- 26/12/2026, Claude Code: thêm `docs/on-tap/tinh-huong.html` và `.pdf` (12 trang): bản đồ 12 thành phần của web demo, 10 tình huống với demo, tình huống theo 8 đầu việc, cách xử lý khi gặp khó. Ảnh chụp demo: `docs/on-tap/hinh/d1–d3`. Hạn chế đã thấy của demo: chỉ cảnh báo từng chỉ số ngoài khoảng train, chưa cảnh báo khi cả tổ hợp nằm xa dữ liệu (ví dụ K = 200 trên A).
- 26/12/2026, Claude Code: thêm `docs/on-tap/tang-1.html` và `.pdf` (3 trang): phần cơ bản cả hai bạn phải nói trôi chảy, kèm 9 câu tự kiểm tra.
- 26/12/2026, Claude Code: bỏ cách ví von thi cử trong `hieu-do-an` và `tang-1`, dùng thẳng thuật ngữ train, kiểm định, test, rò rỉ dữ liệu; xuất lại hai PDF.
- 27/12/2026, Claude Code: đổi "đồ án" thành "đề tài" trong ba tài liệu ôn và chân trang `app.py`; đổi tên `hieu-do-an.*` thành `hieu-de-tai.*`. Quyển vốn đã dùng "đề tài", không sửa.
- 27/12/2026: người dùng cho biết mỗi nhóm dự kiến chỉ 5–10 phút, không trình bày quy trình dài; web demo có bot giữ thức, không cần phương án chống ngủ. Ưu tiên `tang-1.pdf` và câu hỏi theo phân công.
- 27/12/2026, Claude Code: mục 12, 13 của `hieu-de-tai` và mục 7 của `tang-1` đặt đáp án ngay dưới từng câu; mục 13 thêm câu về kiểm định chéo, KNN là gì và đọc hình, để đủ 8 đầu việc.
- 27/12/2026, Claude Code: làm lại web demo để thay slide (người dùng chọn): 4 tab Gợi ý cây trồng, Dữ liệu, Mô hình, Kết quả; chi tiết nằm trong mục bấm mở. Bỏ khung dải xanh, khung Cách dùng, chữ chú thích; bảng 15 láng giềng thu gọn. `demo_core.py` thêm hàm đọc bảng kết quả lần 09, bỏ `crop_ranges`, `crop_label`, `metrics_table`. Mô hình không đổi. Đã cập nhật README mục 12, `tinh-huong`, `tang-1`. Bản đã deploy chỉ đổi khi mã mới được đẩy lên.
- 27/12/2026, Claude Code: tab Dữ liệu của web ghi rõ hình chỉ vẽ 2 trong 7 chỉ số (K, N có mutual information cao nhất trên B); đã kiểm banana, coconut, papaya giao nhau ở cả 7 chỉ số.
- 27/12/2026, Claude Code: thêm `docs/on-tap/mach-y-do.html` và `.pdf` (3 trang): mỗi lựa chọn của đề tài ghi vấn đề, cách làm, lý do, bằng chứng. Người dùng chốt trọng tâm ôn là bài toán, phương pháp và ý đồ; phần code và web không ưu tiên vì đã khai báo công cụ AI.
- 27/12/2026, Claude Code: theo yêu cầu người dùng, gộp `hieu-de-tai`, `tang-1`, `tinh-huong`, `mach-y-do` thành một tệp `docs/on-tap/on-tap.html` + `.pdf` (12 trang), rồi xóa bốn tệp cũ và các hình không còn dùng (h5, h6, d1–d3). Bản cũ của ba tệp đầu và các hình xem ở commit `9fb535e`.
- 27/12/2026, Claude Code: web thêm ô **Mô hình** (KNN mặc định, Gaussian NB, Decision Tree, Random Forest) và mục so bốn mô hình trên mẫu test. Ba mô hình so sánh nạp từ `*_search.joblib`, khớp 440/440 và 1.988/1.988 dự đoán đã lưu. Hàm mới: `load_model`, `tree_path` trong `demo_core.py`. Người dùng chốt **bỏ** ý tưởng báo "Không khuyến nghị" theo ngưỡng khoảng cách: 0 °C vẫn ra tên cây kèm cảnh báo ngoài khoảng.
- 28/12/2026, Claude Code: bảng **Bốn mô hình đoán mẫu này** (hàm `compare_models` trong `app.py`) nay hiện sau mỗi lần chạy với mọi mẫu, có cột điểm; mẫu test có thêm cột đúng/sai. Đã sửa `README.md` mục 12.2 và `docs/on-tap` mục 9.
- 28/12/2026, Claude Code: ô **Mô hình** nay chọn được nhiều (giống demo môn DL); kết quả các mô hình đặt cạnh nhau, căn cứ của từng mô hình ở các tab bên dưới. `show_one`, `show_many`, `predict_all` trong `app.py` thay cho `compare_models` và `predict`. Đã sửa `README.md` mục 12.2 và `docs/on-tap` mục 9.
- 28/12/2026, Claude Code: viết lại `docs/on-tap` mục 7 (15 trang): lúc học, lúc đoán, mẫu ví dụ và ý nghĩa con số của từng mô hình; thêm Hình 5 (`h5_hinh_chuong.png`, mã trong `ve_hinh.py`). Số minh họa tính từ mô hình đã lưu, không có trong quyển.
- 28/12/2026, Claude Code: `docs/on-tap` mục 5 thêm phần **Chọn cấu hình thế nào?** (hai tiêu chí, bốn bước, cách tính bằng số thật, ngưỡng 0,1 điểm, ba mô hình kia) và một câu hỏi ở mục 10; tệp dài 16 trang.
- 28/12/2026, Claude Code: thêm `docs/slide/slide-nhom08.pptx` và `.pdf` (10 trang, dự phòng khi web hoặc phần nói gặp trục trặc). Mạch: vấn đề, dữ liệu, khảo sát, bốn mô hình, rồi mới đi sâu KNN; bìa và trang 2–4 không nhắc KNN theo góp ý của người dùng. Số lấy từ quyển và `docs/on-tap`, chân trang ghi trang tương ứng trong quyển.
- 28/12/2026, Claude Code: `docs/on-tap` mục 7 viết chi tiết cách dự đoán của Gaussian NB (bốn bước, bảng 7 chỉ số, vai trò của độ lệch chuẩn và số mẫu train), Decision Tree, Random Forest; mục 10 thêm câu hỏi về Gaussian NB. Số tính từ mô hình đã lưu, không có trong quyển. Tệp dài 18 trang, bản trước ở `backups/on_tap_20261228/`. Không sửa web và slide.
- 28/12/2026, Claude Code: `docs/on-tap` bù theo bảng phân công: định lý Bayes giải thích từ đầu bằng ví dụ đếm trên train B (mục 7), chọn đặc trưng bằng mutual information và đường cong học tập (mục 5), quy tắc IQR (mục 3), thêm 10 câu hỏi và sửa đánh số bị trùng ở mục 10 (38 câu). Tệp dài 21 trang, bản trước ở `backups/on_tap_20261228b/`.
- 28/12/2026, Claude Code: sắp lại `docs/on-tap` cho dễ đọc theo yêu cầu người dùng: phần A cốt lõi (7 trang, viết lại, có ví dụ KNN tính tay và khung "Nói khi thi"), phần B 38 câu hỏi và web demo, phần C chi tiết giữ từ bản trước. Số mục đã đổi so với các dòng trên. 25 trang, bản trước ở `backups/on_tap_20261228c/`.
- 28/12/2026, Claude Code: thêm `docs/slide/slide-nhom08-ictu.pptx` và `.pdf`: bản sao của `slide-nhom08.pptx` theo màu và logo ICTU (tự dựng theo logo, chưa có mẫu PowerPoint chính thức của trường). Chỉ đổi theme và hai layout; 10 slide, biểu đồ và dữ liệu nhúng giữ nguyên. Sửa nội dung thì phải sửa ở cả hai bản.
