# Prompt Record – SM-WEB – LocNHB – F6-2

> Ghi mọi lần dùng AI tạo ra output được dùng trong bài nộp. Raw output lưu nguyên bản ở `raw_ai_output/` (không sửa). Dữ liệu đưa vào AI chỉ loại Hư cấu (fixture SRS SM-WEB, F3-1).

## Thông tin chung
- **Công cụ:** Google Colab, notebook `F6-2_LocNHB_v2` (bản tải về: `evidence/F6-2_LocNHB.ipynb`), chạy `F6_cost_guardrail.py` + `llm_client.py` + `F2_prompt_chain.py` (bản F2-3 v1.1, không sửa).
- **API:** Gemini API free tier, endpoint OpenAI-compatible.
- **Model:**
  - A = `gemini-3.6-flash`
  - B = `gemini-3.1-flash-lite`
- **Tham số chuỗi F2-3 (giữ cố định cho cả 2 model, = CFG của F2-3):** temperature 0.2, max_tokens 8000, reasoning_effort none, top-p mặc định.
- **Input:** `f2_fixtures/fixture_srs_cart_checkout.md` (10 REQ), trích từ `02_SRS_Storefront.md` (bộ tài liệu v1.4); schema `f2_fixtures/tc_condition.schema.json`.
- **Giá quy đổi** (Standard, Paid tier, tra ngày 2026-11-23 tại https://aistudio.google.com/docs/pricing; ảnh ở `evidence/pricing_*.png`):
  - A: 0,75 USD/1M token vào, 3,75 USD/1M token ra (giá đến 31/12/2026).
  - B: 0,25 / 1,50 USD/1M token.
- **Giờ:** theo UTC+7 (cột `time_vn` trong `f6_attempts.csv`). Cột `time` trong `f6_calls_*.csv` là giờ UTC của runtime Colab.

## Lần dùng AI

| # | Ngày giờ (UTC+7) | Prompt ID + version | Mục đích | Công cụ / model / tham số | Input (nguồn, version) | Raw output (file) | Nguồn kiểm chứng | Quyết định + lý do | Thời gian (phút) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-11-23 17:03 | PR-F2-01/02/03 v1.1 | Task 1 model A (đo token/chi phí + chất lượng) | gemini-3.6-flash, temp 0.2, max_tokens 8000, reasoning none | fixture_srs_cart_checkout.md | raw_ai_output/gemini-3.6-flash-run1_v1.1_PR-F2-0{1,2,3}.txt | Schema + whitelist req_id + fixture | Giữ làm số đo; 23 condition, 0 lỗi schema, 10/10 REQ, 0 hallucination (soát tay) | 5 |
| 2 | 2026-11-23 17:06 | PR-F2-01/02/03 v1.1 | Task 2 model A | như #1 | như #1 | raw_ai_output/gemini-3.6-flash-run2_v1.1_PR-F2-0{1,2,3}.txt | như #1 | Giữ làm số đo; 21 condition, 0 lỗi schema, 10/10 REQ, 0 hallucination | 4 |
| 3 | 2026-11-23 17:07 | PR-F2-01/02/03 v1.1 | Task 3 model A | như #1 | như #1 | raw_ai_output/gemini-3.6-flash-run3_v1.1_PR-F2-0{1,2,3}.txt | như #1 | Giữ làm số đo; 25 condition, 0 lỗi schema, 10/10 REQ, 0 hallucination | 4 |
| 4 | 2026-11-23 17:07 | PR-F2-01/02/03 v1.1 | Task 1 model B | gemini-3.1-flash-lite, cùng tham số #1 | như #1 | raw_ai_output/gemini-3.1-flash-lite-run1_v1.1_PR-F2-0{1,2,3}.txt | như #1 | Giữ làm số đo; 15 condition, 0 lỗi schema, 10/10 REQ, 0 hallucination | 3 |
| 5 | 2026-11-23 17:08 | PR-F2-01/02/03 v1.1 | Task 2 model B | như #4 | như #1 | raw_ai_output/gemini-3.1-flash-lite-run2_v1.1_PR-F2-0{1,2,3}.txt | như #1 | Giữ làm số đo; 15 condition, 0 lỗi schema, 10/10 REQ, 0 hallucination | 3 |
| 6 | 2026-11-23 17:08 | PR-F2-01/02/03 v1.1 | Task 3 model B | như #4 | như #1 | raw_ai_output/gemini-3.1-flash-lite-run3_v1.1_PR-F2-0{1,2,3}.txt | như #1 | Giữ làm số đo; 14 condition, 0 lỗi schema, 10/10 REQ, 0 hallucination | 3 |
| 7 | 2026-11-23 17:15 | PR-F6-G1 v1.0 | Thử vượt ngân sách 500 token (guardrail) | gemini-3.1-flash-lite, temp 0, max_tokens 400 (mẫu) | Prompt cố định của mẫu, không dùng dữ liệu SRS | Không lưu output (chỉ đo token) – log: f6_guardrail_log.txt, f6_guardrail_test.csv | Log Budget | Guardrail hoạt động: cảnh báo 425/500 (80%), dừng 850 > 500 | 1 |
| 8 | 2026-11-23 17:20 | PR-F6-B1 v1.0 | Thử backoff 429 (3 lần 429 mô phỏng, lần 4 gọi thật) | gemini-3.1-flash-lite, temp 0, max_tokens 20, reasoning none | Prompt cố định, không dùng dữ liệu SRS | f6_backoff_log.txt (output 'OK'), f6_backoff_attempts.csv | Log backoff | Backoff hoạt động: chờ 1,46s → 2,99s → 4,06s rồi OK | 1 |

Cột *Thời gian (phút)* là thời gian **ước lượng** cho việc đọc output, đối chiếu và ghi quyết định (không gồm thời gian máy chạy).

## Kết quả đo (tóm tắt – chi tiết `F6_Model_Quality_Cost.csv`)

| Model | Token vào/ra TB mỗi task | Cost/task TB (USD quy đổi) | Chất lượng TB (rubric F6-1) | Chọn |
|---|---|---|---|---|
| gemini-3.6-flash | 5.547 / 3.833 | 0,018535 | 100 | N |
| gemini-3.1-flash-lite | 4.212 / 2.625 | 0,004990 | 100 | **Y** – cả 2 đạt ngưỡng 75, B rẻ hơn 73% (> 20%) |

Lưu ý khi đọc kết quả:
- Coverage là % REQ được phủ (proxy, benchmark do trainer giữ).
- Hallucination là số soát tay. Script tự động đánh dấu 10–21 condition/lần do `source_quote` không nguyên văn: xem `hallucination_review.md`, bản tự động ở `F6_Model_Quality_Cost_auto.csv`.
- B sinh ít condition hơn và thiếu một số lớp biên (xem `hallucination_review.md`). Lựa chọn model nên xác nhận lại khi có coverage theo benchmark.

## Nội dung prompt
### PR-F2-01/02/03 v1.1
Giữ nguyên văn như `F2-3/prompt_record.md`, mục "Nội dung prompt", bản v1.1. Không đổi version cho F6-2, để 2 model chạy cùng prompt.

Biến `{valid_ids}` = REQ-SF-01, 02, 03, 04, 07, 10, 11, 12, 14, 22.

### PR-F6-G1 v1.0 – prompt thử guardrail (nguyên văn mẫu `F6_cost_guardrail.py`)
```
Sinh 5 test condition (JSON) cho yêu cầu: số lượng mỗi sản phẩm trong giỏ từ 1 đến 10.
```
### PR-F6-B1 v1.0 – prompt thử backoff
```
Trả lời đúng một từ: OK
```

## Guardrail đã đặt (bước 5 lab)

| Guardrail | Cấu hình | Bằng chứng |
|---|---|---|
| Giới hạn số lần gọi/phút | `min_interval_s` A = 13 s (free tier 5 RPM), B = 4 s (15 RPM) | `f6_attempts.csv`: các lần gọi A cách nhau ≥ 13,0 s, B cách nhau 4,0 s |
| Ngân sách token | `Budget` 40.000 token/model, cảnh báo 80%, dừng 100%. Đã dùng: A 28.141, B 20.509 | Cell 3; thử vượt ngân sách 500 token ở #7: `evidence/cell5_guardrail_budget.jpg`, `f6_guardrail_log.txt` |
| Backoff khi 429 | `llm_client`: tối đa 5 lần thử, chờ 2^i + random(0–1) s | #8: `evidence/cell6_backoff_429.jpg`, `f6_backoff_log.txt` |
| Lỗi thật | Không có 429/5xx thật trong lần chạy chính | `evidence/cell7_attempts_no_real_errors.jpg` |

Giới hạn của guardrail:
- `Budget` kiểm tra **sau** khi lần gọi đã trả `usage`, nên lần gọi làm vượt ngân sách vẫn được tính (850/500). Guardrail chặn các lần gọi tiếp theo, không chặn chính lần đó.
- Lần gọi bị dừng không có trong `f6_guardrail_test.csv`, vì `Budget.add()` báo lỗi trước `_log()`. Lần gọi đó có trong `f6_attempts.csv`.

## Thay đổi so với mẫu
Danh sách đầy đủ ở docstring đầu `F6_cost_guardrail.py`. Tóm tắt:
- Task là chuỗi F2-3 v1.1 của học viên, thay cho prompt chung.
- Giá thật + URL + ngày tra.
- Ngân sách 20.000 → 40.000 token/model.
- Nhịp gọi theo RPM free tier.
- Chấm rubric F6-1 + ghi CSV.
- Log mọi lần gọi.
- Thêm thử backoff 429 mô phỏng.
- Chạy từng phần (`cost` / `guardrail` / `backoff`).
