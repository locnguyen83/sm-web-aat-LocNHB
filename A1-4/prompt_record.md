# Prompt Record – SM-WEB – LocNHB – A1-4

> Ghi mọi lần dùng AI tạo ra output được dùng trong bài nộp. Raw output lưu nguyên bản ở `raw_ai_output/` (không sửa). Dữ liệu đưa vào AI chỉ loại Công khai/Hư cấu/Giả (F3-1).

| # | Ngày giờ | Prompt ID + version | Mục đích | Công cụ / model / tham số (temperature, top-p, max tokens) | Input (nguồn, version) | Raw output (file) | Nguồn kiểm chứng (SRS/KB/Swagger/UAT) | Quyết định (giữ/sửa/loại) + lý do | Thời gian (phút) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-11-26 10:12:56 (UTC+7) | PR-A1-01 v1.0 | Rà soát SRS theo checklist 4 loại – lượt 1 Giỏ hàng | Google Colab (`A1-4_LocNHB.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none | `02_SRS_Storefront.md` mục 2 + mục 3.1 (REQ-SF-01…07), dán nguyên văn | raw_ai_output/2026-11-26_PR-A1-01_1.txt (1019 token vào / 740 ra) | SRS mục 2, 3.1 | 4 phát hiện: giữ AI1-01 (RV-02), AI1-04 (RV-06); sửa: gộp AI1-02 + AI1-03 thành RV-03 (cùng REQ, cùng trích dẫn); 0 loại – mọi trích dẫn có nguyên văn trong SRS | |
| 2 | 2026-11-26 10:13:21 (UTC+7) | PR-A1-01 v1.0 | Rà soát SRS theo checklist 4 loại – lượt 2 Checkout + KB-02 | Google Colab (`A1-4_LocNHB.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none | `02_SRS_Storefront.md` mục 2 + mục 3.2 (REQ-SF-10, 11, 12, 15, 16) + `KB-02_Van_chuyen.md` toàn bộ, dán nguyên văn | raw_ai_output/2026-11-26_PR-A1-01_2.txt (1286 token vào / 756 ra) | SRS mục 3.2, KB-02 | 4 phát hiện: giữ AI2-03 (RV-04); sửa: gộp AI2-01 + AI2-04 thành RV-01, sửa nguồn đối chiếu AI2-02 thành KB-02 mục 4 (RV-05); 0 loại | |
| 3 | 2026-11-26 10:19:21 (UTC+7) | PR-A1-02 v1.0 | Gợi ý product risk + likelihood × impact | Google Colab (`A1-4_LocNHB.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none | 12 REQ (INPUT_1 + INPUT_2) + 6 dòng Keep/Edit của `A1_Review_Log.csv` | raw_ai_output/2026-11-26_PR-A1-02_1.txt (2353 token vào / 881 ra) | SRS mục 3.1, 3.2, KB-02, review log | 4 gợi ý, đều sửa: AIR-01 → R-02 (viết lại thành product risk, tác động 3 → 2), AIR-02 → R-01 (thêm phụ phí 30 kg, BVA đủ ngưỡng), AIR-03 → R-04 (tác động 2 → 3), AIR-04 → R-08 (bỏ ngưỡng "< 2s" AI tự đặt, không có trong SRS) | |

## Nội dung prompt (theo version)
### PR-A1-01 v1.0
System:
```
Bạn là tester rà soát đặc tả yêu cầu phần mềm trước khi thiết kế test. Bạn chỉ dựa vào tài liệu được cung cấp.
```
User (lượt 1: `scope` = mục 2 và 3.1, `valid_ids` = REQ-SF-01…07, `prefix` = AI1, `input` = INPUT_1; lượt 2: `scope` = mục 2, 3.2 và KB-02, `valid_ids` = REQ-SF-10, 11, 12, 15, 16, `prefix` = AI2, `input` = INPUT_2):
```
Bối cảnh: Dự án SM-WEB – SaoMai Tools Storefront (hư cấu, dùng cho đào tạo), feature Giỏ hàng & Checkout.
Phạm vi lượt này: {scope}.

Nhiệm vụ: Rà soát các yêu cầu trong <INPUT> theo checklist 4 loại:
1. Thieu: thiếu thông tin cần để hiện thực hoặc kiểm thử (điều kiện, giá trị, tiêu chí chấp nhận).
2. Mau thuan: hai nội dung trong <INPUT> nói khác nhau (giữa các yêu cầu, hoặc giữa yêu cầu và tài liệu chính sách KB nếu có).
3. Mo ho: một câu có thể hiểu theo nhiều cách, dẫn tới kết quả mong đợi khác nhau.
4. Khong kiem thu duoc: không có tiêu chí đo được để kết luận đạt/không đạt.

Ràng buộc:
- Chỉ dùng nội dung trong <INPUT>. Không dùng kiến thức bên ngoài, không thêm yêu cầu không có trong <INPUT>.
- srs_quote: trích NGUYÊN VĂN một đoạn liên tục có trong <INPUT>, không diễn đạt lại.
- req_id chỉ được là một trong: {valid_ids}.
- cross_check_source: ghi nguồn đối chiếu (SRS mục ..., hoặc KB-02 mục ...).
- Không có căn cứ trong <INPUT> thì không ghi phát hiện.

Output: CHỈ một mảng JSON, không kèm giải thích. Mỗi phần tử có đúng các khóa:
issue_id ("{prefix}-01", "{prefix}-02", ...), req_id, issue_type (Thieu | Mau thuan | Mo ho | Khong kiem thu duoc),
srs_quote, cross_check_source, reason, clarification_question_to_BA, severity (Critical | Major | Minor).

<INPUT>
{input}
</INPUT>
```
Change log: v1.0 → v1.1: …

### PR-A1-02 v1.0
User (nội dung `INPUT_1`, `INPUT_2` như PR-A1-01; `log_text` = các dòng Keep/Edit của A1_Review_Log.csv dạng `issue_id | req_id | srs_quote | reason`):
```
Bối cảnh: Dự án SM-WEB (hư cấu, đào tạo), feature Giỏ hàng & Checkout. Lập test plan theo rủi ro.
Nhiệm vụ: Từ các yêu cầu và các vấn đề đã kiểm chứng dưới đây, liệt kê product risk (sự kiện bất lợi cụ thể có thể xảy ra với người dùng/doanh nghiệp).
Chấm likelihood 1–3 và impact 1–3, mỗi điểm kèm lý do; score = likelihood × impact.
Chỉ dùng nội dung được cung cấp. req_ids chỉ được lấy từ: REQ-SF-01, REQ-SF-02, REQ-SF-03, REQ-SF-04, REQ-SF-05, REQ-SF-06, REQ-SF-07, REQ-SF-10, REQ-SF-11, REQ-SF-12, REQ-SF-15, REQ-SF-16.
Output: CHỈ một mảng JSON, mỗi phần tử có khóa: risk_id ("AIR-01", ...), description, likelihood, likelihood_reason, impact, impact_reason, score, req_ids, test_approach.

<YEU_CAU>
{INPUT_1}

{INPUT_2}
</YEU_CAU>

<VAN_DE_DA_KIEM_CHUNG>
{log_text}
</VAN_DE_DA_KIEM_CHUNG>
```
