# F6-2 – Soát hallucination và ghi chú chất lượng (LocNHB, 2026-11-23)

**Nguồn:** `raw_ai_output/*_PR-F2-02.txt` (6 lần chạy, output của PR-F2-02 v1.1), đối chiếu với `F2-3/f2_fixtures/fixture_srs_cart_checkout.md`.

**Định nghĩa** (rubric F6-1, `05b_Tai_lieu_bo_sung.md`): condition bịa là condition có req_id hoặc giá trị/quy tắc không có trong fixture.

## Vì sao điểm tự động khác điểm soát tay
`F2_prompt_chain.evaluate()` đánh dấu `suspected_hallucination` khi req_id nằm ngoài whitelist **hoặc** 20 ký tự đầu của `source_quote` không có nguyên văn trong fixture.

Ở v1.1, `source_quote` được trích từ `mo_ta`/`quy_tac` do PR-F2-01 sinh ra. PR-F2-01 hay diễn đạt lại tiêu chí chấp nhận (lỗi đã ghi trong F2-3, đề xuất v1.2), nên phần lớn condition bị đánh dấu dù nội dung đúng fixture.

Bảng tự động gốc của script được giữ ở `F6_Model_Quality_Cost_auto.csv`. Bảng nộp `F6_Model_Quality_Cost.csv` dùng số soát tay.

| Lần chạy | Số condition | Tự động đánh dấu | req_id ngoài whitelist | Hallucination soát tay |
|---|---|---|---|---|
| gemini-3.6-flash run1 | 23 | 13 | 0 | 0 |
| gemini-3.6-flash run2 | 21 | 21 | 0 | 0 |
| gemini-3.6-flash run3 | 25 | 21 | 0 | 0 |
| gemini-3.1-flash-lite run1 | 15 | 10 | 0 | 0 |
| gemini-3.1-flash-lite run2 | 15 | 14 | 0 | 0 |
| gemini-3.1-flash-lite run3 | 14 | 10 | 0 | 0 |

**Kết quả soát:** mọi giá trị trong condition đều có căn cứ trong fixture:
- biên số lượng 0/1/10/11 (REQ-SF-03);
- CVV 2/3/4/5 chữ số, định dạng 0000-0000-0000-0000, ngày hết hạn quá khứ (REQ-SF-22);
- thiếu trường địa chỉ (REQ-SF-12);
- 4 bước checkout (REQ-SF-10).

Các ví dụ dữ liệu như `1234-5678-9012-3456`, `01/2020`, `12/2026` là dữ liệu kiểm thử cho quy tắc có trong fixture, không phải quy tắc mới.

Hai condition gần ranh giới, được tính là có căn cứ:
- 3.6-flash run3 C-25 (tên chủ thẻ để trống): tên chủ thẻ là trường bắt buộc của REQ-SF-22, kèm quy tắc "trường sai định dạng → không thanh toán, hiển thị lỗi".
- 3.6-flash run3 C-14 (bỏ qua đăng nhập để vào bước địa chỉ): là ca âm của REQ-SF-11.

## Khác biệt chất lượng mà rubric proxy không thể hiện
Coverage trong bảng là % REQ được phủ, dùng làm proxy vì benchmark do trainer giữ. Cả 2 model đều đạt 10/10 REQ ở cả 3 lần chạy.

Nếu so theo lớp tương đương/giá trị biên (quy ước `05_Lab_Guides.md` 1.3), gemini-3.1-flash-lite sinh ít condition hơn (14–15 so với 21–25) và thiếu:
- xóa dòng sản phẩm (REQ-SF-04);
- CVV 3/4/5 chữ số, chỉ có ca 2 chữ số (REQ-SF-22);
- ca thẻ hợp lệ (REQ-SF-22);
- ca đi đủ 4 bước hợp lệ (REQ-SF-10).

Coverage thật so với benchmark của B vì vậy có thể thấp hơn A. Mentor nên chấm lại coverage bằng benchmark trước khi chốt lựa chọn model.
