# Prompt Record – SM-WEB – LocNHB – A2-3

> Ghi mọi lần dùng AI tạo ra output được dùng trong bài nộp. Raw output lưu nguyên bản ở `raw_ai_output/` (không sửa). Dữ liệu đưa vào AI chỉ loại Công khai/Hư cấu/Giả (F3-1).

| # | Ngày giờ | Prompt ID + version | Mục đích | Công cụ / model / tham số (temperature, top-p, max tokens) | Input (nguồn, version) | Raw output (file) | Nguồn kiểm chứng (SRS/KB/Swagger/UAT) | Quyết định (giữ/sửa/loại) + lý do | Thời gian (phút) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-04 15:27:23 (UTC+7) | PR-A2-01 v1.0 | Sinh condition EP cho Giỏ hàng & Checkout (v1) | Google Colab (`A2-3_LocNHB.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | `02_SRS_Storefront.md` mục 2, 3 (3.1–3.4), 4 + toàn bộ `KB/` (KB-01…06) + câu trả lời BA RV-01…06 (`A1-4/A1_Review_Log.csv`), dán nguyên văn | raw_ai_output/2026-12-04_PR-A2-01_1.txt (4966 token vào / 1325 ra) | SRS mục 3–4, KB-02, KB-03, KB-06, BA RV-01…06 | 12 condition: giữ 9, sửa 3, loại trùng 0, loại hallucination 0 (EP-05, EP-06, EP-12 sửa). Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 2 | 2026-12-04 15:27:28 (UTC+7) | PR-A2-02 v1.0 | Sinh condition BVA cho Giỏ hàng & Checkout (v1) | Google Colab (`A2-3_LocNHB.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | `02_SRS_Storefront.md` mục 2, 3 (3.1–3.4), 4 + toàn bộ `KB/` (KB-01…06) + câu trả lời BA RV-01…06 (`A1-4/A1_Review_Log.csv`), dán nguyên văn | raw_ai_output/2026-12-04_PR-A2-02_1.txt (4977 token vào / 2031 ra) | SRS mục 3–4, KB-02, KB-03, KB-06, BA RV-01…06 | 20 condition: giữ 17, sửa 3, loại trùng 0, loại hallucination 0 (BVA-09, BVA-13, BVA-14 sửa). Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 3 | 2026-12-04 15:27:31 (UTC+7) | PR-A2-03 v1.0 | Sinh condition Decision table cho Giỏ hàng & Checkout (v1) | Google Colab (`A2-3_LocNHB.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | `02_SRS_Storefront.md` mục 2, 3 (3.1–3.4), 4 + toàn bộ `KB/` (KB-01…06) + câu trả lời BA RV-01…06 (`A1-4/A1_Review_Log.csv`), dán nguyên văn | raw_ai_output/2026-12-04_PR-A2-03_1.txt (4960 token vào / 1256 ra) | SRS mục 3–4, KB-02, KB-03, KB-06, BA RV-01…06 | 12 condition: giữ 2, sửa 3, loại trùng 7, loại hallucination 0 (DT-04, DT-05, DT-08 sửa). Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 4 | 2026-12-04 15:27:34 (UTC+7) | PR-A2-04 v1.0 | Sinh condition State transition cho Giỏ hàng & Checkout (v1) | Google Colab (`A2-3_LocNHB.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | `02_SRS_Storefront.md` mục 2, 3 (3.1–3.4), 4 + toàn bộ `KB/` (KB-01…06) + câu trả lời BA RV-01…06 (`A1-4/A1_Review_Log.csv`), dán nguyên văn | raw_ai_output/2026-12-04_PR-A2-04_1.txt (4954 token vào / 993 ra) | SRS mục 3–4, KB-02, KB-03, KB-06, BA RV-01…06 | 10 condition: giữ 9, sửa 1, loại trùng 0, loại hallucination 0 (ST-04 sửa). Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 5 | 2026-12-04 15:27:40 (UTC+7) | PR-A2-05 v1.0 | Sinh condition Pairwise cho Giỏ hàng & Checkout (v1) | Google Colab (`A2-3_LocNHB.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | `02_SRS_Storefront.md` mục 2, 3 (3.1–3.4), 4 + toàn bộ `KB/` (KB-01…06) + câu trả lời BA RV-01…06 (`A1-4/A1_Review_Log.csv`), dán nguyên văn | raw_ai_output/2026-12-04_PR-A2-05_1.txt (4975 token vào / 1326 ra) | SRS mục 3–4, KB-02, KB-03, KB-06, BA RV-01…06 | 13 condition: giữ 4, sửa 0, loại trùng 9, loại hallucination 0. Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 6 | 2026-12-04 15:42:06 (UTC+7) | PR-A2-01 v1.1 | Lượt bổ sung v1: EP cho 7 REQ ưu tiên Cao chưa có condition | Google Colab (`A2-3_LocNHB_v1.1.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | Giống v1.0 | raw_ai_output/2026-12-04_PR-A2-01_2.txt (5079 token vào / 1256 ra) | SRS mục 3–4, KB-02, KB-03, KB-06, BA RV-01…06 | 12 condition: giữ 11, sửa 0, loại trùng 1, loại hallucination 0. Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 7 | 2026-12-04 15:42:10 (UTC+7) | PR-A2-02 v1.1 | Lượt bổ sung v1: BVA cho 7 REQ ưu tiên Cao chưa có condition | Google Colab (`A2-3_LocNHB_v1.1.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | Giống v1.0 | raw_ai_output/2026-12-04_PR-A2-02_2.txt (5090 token vào / 1330 ra) | SRS mục 3–4, KB-02, KB-03, KB-06, BA RV-01…06 | 13 condition: giữ 4, sửa 0, loại trùng 9, loại hallucination 0. Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 8 | 2026-12-04 15:42:14 (UTC+7) | PR-A2-03 v1.1 | Lượt bổ sung v1: Decision table cho 7 REQ ưu tiên Cao chưa có condition | Google Colab (`A2-3_LocNHB_v1.1.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | Giống v1.0 | raw_ai_output/2026-12-04_PR-A2-03_2.txt (5073 token vào / 1284 ra) | SRS mục 3–4, KB-02, KB-03, KB-06, BA RV-01…06 | 13 condition: giữ 5, sửa 0, loại trùng 8, loại hallucination 0. Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 9 | 2026-12-04 15:42:18 (UTC+7) | PR-A2-04 v1.1 | Lượt bổ sung v1: State transition cho 7 REQ ưu tiên Cao chưa có condition | Google Colab (`A2-3_LocNHB_v1.1.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | Giống v1.0 | raw_ai_output/2026-12-04_PR-A2-04_2.txt (5067 token vào / 925 ra) | SRS mục 3–4, KB-02, KB-03, KB-06, BA RV-01…06 | 8 condition: giữ 3, sửa 0, loại trùng 5, loại hallucination 0. Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 10 | 2026-12-04 15:42:22 (UTC+7) | PR-A2-05 v1.1 | Lượt bổ sung v1: Pairwise cho 7 REQ ưu tiên Cao chưa có condition | Google Colab (`A2-3_LocNHB_v1.1.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | Giống v1.0 | raw_ai_output/2026-12-04_PR-A2-05_2.txt (5088 token vào / 1262 ra) | SRS mục 3–4, KB-02, KB-03, KB-06, BA RV-01…06 | 12 condition: giữ 1, sửa 0, loại trùng 11, loại hallucination 0. Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 11 | 2026-12-04 15:54:24 (UTC+7) | PR-A2-01 v2.0 | Sinh condition EP v2 cho phần thiếu sau khi đối chiếu benchmark | Google Colab (`A2-3_LocNHB_v2.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | Input v1.0 + `02_SRS_Storefront.md` mục 5 (REQ-NF-01…03) | raw_ai_output/2026-12-04_PR-A2-01_3.txt (5322 token vào / 1583 ra) | SRS mục 3–4, 5, KB-02, KB-03, KB-06, BA RV-01…06 | 15 condition: giữ 0, sửa 3, loại trùng 12, loại hallucination 0 (EP2-06, EP2-09, EP2-15 sửa). Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 12 | 2026-12-04 15:54:29 (UTC+7) | PR-A2-02 v2.0 | Sinh condition BVA v2 cho phần thiếu sau khi đối chiếu benchmark | Google Colab (`A2-3_LocNHB_v2.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | Input v1.0 + `02_SRS_Storefront.md` mục 5 (REQ-NF-01…03) | raw_ai_output/2026-12-04_PR-A2-02_3.txt (5282 token vào / 2761 ra) | SRS mục 3–4, 5, KB-02, KB-03, KB-06, BA RV-01…06 | 27 condition: giữ 2, sửa 5, loại trùng 20, loại hallucination 0 (BVA2-17, BVA2-18, BVA2-19, BVA2-20, BVA2-21 sửa). Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 13 | 2026-12-04 15:54:32 (UTC+7) | PR-A2-03 v2.0 | Sinh condition Decision table v2 cho phần thiếu sau khi đối chiếu benchmark | Google Colab (`A2-3_LocNHB_v2.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | Input v1.0 + `02_SRS_Storefront.md` mục 5 (REQ-NF-01…03) | raw_ai_output/2026-12-04_PR-A2-03_3.txt (5291 token vào / 1600 ra) | SRS mục 3–4, 5, KB-02, KB-03, KB-06, BA RV-01…06 | 14 condition: giữ 3, sửa 3, loại trùng 8, loại hallucination 0 (DT2-11, DT2-12, DT2-13 sửa). Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 14 | 2026-12-04 15:54:35 (UTC+7) | PR-A2-04 v2.0 | Sinh condition State transition v2 cho phần thiếu sau khi đối chiếu benchmark | Google Colab (`A2-3_LocNHB_v2.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | Input v1.0 + `02_SRS_Storefront.md` mục 5 (REQ-NF-01…03) | raw_ai_output/2026-12-04_PR-A2-04_3.txt (5265 token vào / 1231 ra) | SRS mục 3–4, 5, KB-02, KB-03, KB-06, BA RV-01…06 | 10 condition: giữ 0, sửa 0, loại trùng 10, loại hallucination 0. Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |
| 15 | 2026-12-04 15:54:39 (UTC+7) | PR-A2-05 v2.0 | Sinh condition Pairwise v2 cho phần thiếu sau khi đối chiếu benchmark | Google Colab (`A2-3_LocNHB_v2.ipynb`) + `llm_client.py`, Gemini API free tier, `gemini-3.1-flash-lite`, temperature 0.2, max_tokens 8000, reasoning_effort none (top-p mặc định) | Input v1.0 + `02_SRS_Storefront.md` mục 5 (REQ-NF-01…03) | raw_ai_output/2026-12-04_PR-A2-05_3.txt (5308 token vào / 1086 ra) | SRS mục 3–4, 5, KB-02, KB-03, KB-06, BA RV-01…06 | 9 condition: giữ 4, sửa 0, loại trùng 5, loại hallucination 0. Lý do từng dòng ở cột notes của `A2_Test_Design_Coverage.csv` | |

## Nội dung prompt (theo version)

System (mọi version):
```
Bạn là tester thiết kế test condition cho đặc tả Giỏ hàng & Checkout. Bạn chỉ dựa vào tài liệu được cung cấp.
```

User: phần sau `<INPUT>` là nội dung Cell 2 của notebook (input nêu ở bảng trên), không chép lại ở đây.

### PR-A2-01 v1.0 (EP)
```
Bối cảnh: Dự án SM-WEB – SaoMai Tools Storefront (hư cấu, đào tạo), feature Giỏ hàng & Checkout.
Nhiệm vụ: Sinh test condition bằng kỹ thuật Equivalence Partitioning (EP) cho các yêu cầu trong
<INPUT>
{INPUT}
</INPUT>
```

### PR-A2-02 v1.0 (BVA)
```
Bối cảnh: Dự án SM-WEB – SaoMai Tools Storefront (hư cấu, đào tạo), feature Giỏ hàng & Checkout.
Nhiệm vụ: Sinh test condition bằng kỹ thuật Boundary Value Analysis (BVA) cho các yêu cầu trong
<INPUT>
{INPUT}
</INPUT>
```

### PR-A2-03 v1.0 (Decision table)
```
Bối cảnh: Dự án SM-WEB – SaoMai Tools Storefront (hư cấu, đào tạo), feature Giỏ hàng & Checkout.
Nhiệm vụ: Sinh test condition bằng kỹ thuật Decision Table cho các yêu cầu trong
<INPUT>
{INPUT}
</INPUT>
```

### PR-A2-04 v1.0 (State transition)
```
Bối cảnh: Dự án SM-WEB – SaoMai Tools Storefront (hư cấu, đào tạo), feature Giỏ hàng & Checkout.
Nhiệm vụ: Sinh test condition bằng kỹ thuật State Transition cho các yêu cầu trong
<INPUT>
{INPUT}
</INPUT>
```

### PR-A2-05 v1.0 (Pairwise)
```
Bối cảnh: Dự án SM-WEB – SaoMai Tools Storefront (hư cấu, đào tạo), feature Giỏ hàng & Checkout.
Nhiệm vụ: Sinh test condition bằng kỹ thuật Pairwise Testing cho các yêu cầu trong
<INPUT>
{INPUT}
</INPUT>
```

### PR-A2-01…05 v1.1
Giống v1.0, thêm một dòng ngay sau dòng "Nhiệm vụ:" và đổi tiền tố condition_id (EP11-, BVA11-, DT11-, ST11-, PW11-):
```
Phạm vi lượt bổ sung (v1.1): CHỈ sinh condition cho các REQ ưu tiên Cao chưa có condition ở lượt trước: REQ-SF-01, REQ-SF-02, REQ-SF-04, REQ-SF-11, REQ-SF-13, REQ-SF-14, REQ-SF-30. Nếu kỹ thuật này không áp dụng được cho một REQ thì bỏ qua REQ đó, không ép.
```

### PR-A2-01 v2.0 (EP)
```
Bối cảnh: Dự án SM-WEB – SaoMai Tools Storefront (hư cấu, đào tạo), feature Giỏ hàng & Checkout.
Nhiệm vụ: Sinh test condition bằng kỹ thuật Equivalence Partitioning (EP) cho các yêu cầu trong
<INPUT>
{INPUT}
</INPUT>
```

### PR-A2-02 v2.0 (BVA)
```
Bối cảnh: Dự án SM-WEB – SaoMai Tools Storefront (hư cấu, đào tạo), feature Giỏ hàng & Checkout.
Nhiệm vụ: Sinh test condition bằng kỹ thuật Boundary Value Analysis (BVA) cho các yêu cầu trong
<INPUT>
{INPUT}
</INPUT>
```

### PR-A2-03 v2.0 (Decision table)
```
Bối cảnh: Dự án SM-WEB – SaoMai Tools Storefront (hư cấu, đào tạo), feature Giỏ hàng & Checkout.
Nhiệm vụ: Sinh test condition bằng kỹ thuật Decision Table cho các yêu cầu trong
<INPUT>
{INPUT}
</INPUT>
```

### PR-A2-04 v2.0 (State transition)
```
Bối cảnh: Dự án SM-WEB – SaoMai Tools Storefront (hư cấu, đào tạo), feature Giỏ hàng & Checkout.
Nhiệm vụ: Sinh test condition bằng kỹ thuật State Transition cho các yêu cầu trong
<INPUT>
{INPUT}
</INPUT>
```

### PR-A2-05 v2.0 (Pairwise)
```
Bối cảnh: Dự án SM-WEB – SaoMai Tools Storefront (hư cấu, đào tạo), feature Giỏ hàng & Checkout.
Nhiệm vụ: Sinh test condition bằng kỹ thuật Pairwise Testing cho các yêu cầu trong
<INPUT>
{INPUT}
</INPUT>
```

## Change log

**v1.0 → v1.1** (04/12/2026, sau review v1.0, trước khi mở benchmark): 7 REQ ưu tiên Cao chưa có condition (REQ-SF-01, 02, 04, 11, 13, 14, 30) → thêm dòng phạm vi chỉ sinh cho 7 REQ này. Input, model, tham số giữ nguyên. Kết quả: cả 7 REQ có ≥ 1 condition Keep/Edit.

**v1 → v2.0** (04/12/2026, sau khi đối chiếu benchmark v1 = 63,3%):
- Input: thêm SRS mục 5; danh sách req_id thêm REQ-NF-01, REQ-NF-03 (REQ-NF-02 là quy định dữ liệu test, không đưa vào). Lý do: benchmark có TC-30 (REQ-NF-01) mà v1 không thể sinh vì REQ-NF-01 không có trong input. Lab guide ghi đầu vào là mục 3–4, nên đây là điểm lệch có chủ đích.
- Thêm phần "Cách làm (bắt buộc)" chung: duyệt lần lượt từng REQ; với mục 3.3 xét riêng từng phương thức và từng trường; tự loại trùng theo duplicate rule trước khi trả kết quả. Lý do: v1 bỏ sót REQ-SF-20, 22 (số thẻ, ngày hết hạn), 24 và có nhiều condition trùng.
- EP: tách lớp không hợp lệ theo từng loại sai (sai kiểu, sai định dạng, để trống, sai quyền, sai xác thực), áp dụng cả mục 4 và 5. Lý do: v1 Miss TC-18, 20, 24, 28, 29, 30, Partial TC-08.
- BVA: làm biên cho mọi giới hạn kể cả độ dài tối thiểu và ngày hết hạn, cả hai đầu khoảng. Lý do: Partial TC-11, 27; Miss TC-21.
- Decision table: chỉ dùng khi kết quả phụ thuộc ≥ 2 điều kiện, mỗi cột luật một condition, ghi đủ giá trị mọi điều kiện. Lý do: v1 DT là EP trá hình (DT-01…03, 06, 07, 09, 10 trùng EP).
- State transition: thêm thêm sản phẩm đã có trong giỏ, đổi số lượng, xóa dòng cuối, chuyển trạng thái bị chặn. Lý do: Miss TC-02.
- Pairwise: một nhóm tham số độc lập, tổ hợp all-pairs ghi đủ mọi tham số, không dùng tham số suy ra. Lý do: v1 PW dùng "Loại SKU" suy ra từ số lượng (PW-01…05 trùng BVA/EP). Chưa dùng PICT; tổ hợp do AI sinh, đã kiểm tra tay: PW2-01…04 phủ đủ mọi cặp của 3 tham số nhị phân.
- Model, tham số, system prompt, ràng buộc và định dạng output giữ nguyên v1.0 để so sánh được.

Kết quả v2.0: AI vẫn bỏ qua TC-02 (cộng dồn số lượng) dù prompt ST yêu cầu rõ, và không sinh condition cho REQ-SF-20 số thẻ, REQ-API-02 nhánh 401, REQ-API-03, REQ-NF-01. Chi tiết ở `coverage_summary.md`.
