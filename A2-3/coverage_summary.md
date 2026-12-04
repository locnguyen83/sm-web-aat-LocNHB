# Coverage Summary – A2-3 – LocNHB

Benchmark: `KEY_AAT_coverage_benchmark` (30 condition, TC-01…TC-30), mở sau khi chốt v1. Quy tắc: Lab Guide mục 1.3. Coverage = (Match + 0,5 × Partial) / 30 × 100. Mỗi condition benchmark chỉ khớp 1 lần; lấy mức khớp cao nhất. Chỉ tính condition có quyết định Keep/Edit; Reject-duplicate không tính.

**Cách tính v2:** bộ v2 = condition v1 sau review + condition bổ sung từ lượt prompt v2.0 (cùng file `A2_Test_Design_Coverage.csv`, cột version). Lượt v2.0 nhắm vào phần thiếu, không sinh lại phần đã đạt; nếu chấm riêng lượt v2.0 thì chỉ 13,3%.

| | v1 | v2 |
|---|---|---|
| Condition AI sinh | 125 (v1.0: 67, v1.1: 58) | +75 (v2.0) |
| Condition sau review (Keep/Edit) | 75 | 95 |
| Match | 16 | 19 |
| Partial | 6 | 6 |
| Miss | 8 | 5 |
| Extra (dòng condition) | 22 | 31 |
| Hallucination | 0 | 0 |
| **Coverage** | **63.3%** | **73.3%** |

Ngưỡng lab: coverage v2 ≥ 70% → **đạt** (mức 70–79%). Điều kiện bắt buộc: mọi REQ ưu tiên Cao có ≥ 1 condition → **đạt** (REQ-SF-01, 02, 03, 04, 10, 11, 12, 13, 14, 30, 31 đều có condition Keep/Edit).

## Đối chiếu từng condition benchmark

| benchmark | REQ | condition benchmark | v1 | v2 | condition khớp (v2) |
|---|---|---|---|---|---|
| TC-01 | REQ-SF-01 | Thêm 1 sản phẩm còn hàng vào giỏ | Match | Match | EP01-01, BVA11-01 |
| TC-02 | REQ-SF-01 | Thêm cùng sản phẩm lần 2 → cộng dồn số lượng | Miss | Miss | – |
| TC-03 | REQ-SF-02 | Sản phẩm hết hàng không thêm được | Match | Match | EP02-02 |
| TC-04 | REQ-SF-03 | Số lượng = 0 | Match | Match | BVA-01 |
| TC-05 | REQ-SF-03 | Số lượng = 1 | Match | Match | BVA-02 |
| TC-06 | REQ-SF-03 | Số lượng = 10 | Match | Match | BVA-03 |
| TC-07 | REQ-SF-03 | Số lượng = 11 | Match | Match | BVA-04 |
| TC-08 | REQ-SF-03 | Số lượng âm / ký tự / số thập phân | Partial | Partial | EP-02 |
| TC-09 | REQ-SF-04 | Đổi số lượng → tổng tính lại đúng | Match | Match | EP04-01 |
| TC-10 | REQ-SF-04 | Xóa dòng cuối → giỏ rỗng, tổng = 0 | Match | Match | ST11-04 |
| TC-11 | REQ-SF-06 | Số lượng 19 / 20 / 21 – giảm 5% (ghi mâu thuẫn với SF-03) | Partial | Partial | EP-04, BVA-05, BVA-06, BVA-07 |
| TC-12 | REQ-SF-07 | Giỏ giữ nguyên sau đăng xuất/đăng nhập | Match | Match | ST-10 |
| TC-13 | REQ-SF-10 | Không thể sang bước sau khi bước trước chưa hợp lệ | Match | Match | ST-05 |
| TC-14 | REQ-SF-11 | Khách chưa đăng nhập ở bước 2 thấy form đăng nhập/đăng ký | Match | Match | EP11-02 |
| TC-15 | REQ-SF-12 | Thiếu từng trường bắt buộc của địa chỉ (5 trường) | Match | Match | DT-05 |
| TC-16 | REQ-SF-14 | Thanh toán thành công → mã hóa đơn duy nhất, hiện trong mục Hóa đơn | Partial | Partial | ST-04, EP14-01 |
| TC-17 | REQ-SF-15 | Ngưỡng miễn phí vận chuyển 499.999 / 500.000 (ghi mâu thuẫn 300.000 vs 500.000) | Match | Match | BVA-10, BVA-11, BVA-12 |
| TC-18 | REQ-SF-20 | Chuyển khoản: số tài khoản có chữ cái → lỗi | Miss | Match | EP2-06 |
| TC-19 | REQ-SF-21 | COD với đơn 5.000.000 / 5.000.001 | Match | Match | BVA-15, BVA-16 |
| TC-20 | REQ-SF-22 | Thẻ: định dạng số thẻ sai | Miss | Miss | – |
| TC-21 | REQ-SF-22 | Thẻ: ngày hết hạn tháng trước / tháng hiện tại | Miss | Partial | EP2-09 |
| TC-22 | REQ-SF-22 | Thẻ: CVV 2 / 3 / 4 / 5 chữ số | Match | Match | BVA-17, BVA-18, BVA-19, BVA-20 |
| TC-23 | REQ-SF-23 | Trả góp: chọn từng kỳ hạn 3/6/9/12; đơn dưới ngưỡng (ghi thiếu ngưỡng) | Partial | Match | BVA2-17 |
| TC-24 | REQ-SF-24 | Thẻ quà tặng: mã/xác thực rỗng hoặc sai | Miss | Partial | BVA2-19, BVA2-20, BVA2-21 |
| TC-25 | REQ-SF-30 | Chỉ thấy hóa đơn của chính mình | Match | Match | EP30-01 |
| TC-26 | REQ-SF-31 | Đổi mã hóa đơn trên URL/API → API trả 403 (UI không hiển thị dữ liệu) | Partial | Partial | DT-12 |
| TC-27 | REQ-SF-32 | Mật khẩu thiếu từng nhóm ký tự / 7 vs 8 ký tự | Partial | Match | BVA2-22, BVA2-23 |
| TC-28 | REQ-API-02 | API thiếu/sai token → 401 | Miss | Miss | – |
| TC-29 | REQ-API-03 | API dữ liệu sai kiểu/vượt giới hạn → 4xx, không 5xx | Miss | Miss | – |
| TC-30 | REQ-NF-01 | Sau thanh toán chỉ hiển thị 4 số cuối thẻ | Miss | Miss | – |

## Phân tích nguyên nhân thiếu coverage

| benchmark | Kết quả v2 | Nguyên nhân |
|---|---|---|
| TC-02 (cộng dồn khi thêm lần 2) | Miss | SRS REQ-SF-01 chỉ nêu "giỏ có thêm N đơn vị"; cả v1 và v2 AI không suy ra tình huống sản phẩm đã có trong giỏ, kể cả khi prompt ST v2.0 yêu cầu rõ. |
| TC-20 (số thẻ sai định dạng) | Miss | AI v2.0 làm EP cho REQ-SF-22 nhưng chỉ sinh ngày hết hạn và CVV, bỏ qua trường số thẻ 0000-0000-0000-0000. |
| TC-28, TC-29 (API âm tính) | Miss | AI chỉ sinh 1 condition API (EP2-15, nhánh 403 – Extra); không sinh nhánh 401 thiếu/sai token (REQ-API-02) và dữ liệu sai kiểu/vượt giới hạn (REQ-API-03). Prompt nói chung chung "áp dụng cho API", chưa liệt kê từng nhánh. |
| TC-30 (chỉ hiện 4 số cuối thẻ) | Miss | v1: REQ-NF-01 không có trong input/danh sách req_id. v2: đã thêm nhưng AI vẫn không sinh condition. |
| TC-08 | Partial | Có lớp < 1 (EP-02) nhưng không có lớp ký tự / số thập phân. |
| TC-11 | Partial | Có 19, 20 (BVA-06, 07) nhưng thiếu 21. BA RV-02 đã giải quyết mâu thuẫn SF-03/SF-06 (11–19 không hợp lệ, 20–100 mua sỉ). |
| TC-16 | Partial | Có "thanh toán thành công" nhưng thiếu "mã hóa đơn duy nhất" và "hiện trong mục Hóa đơn". |
| TC-21 | Partial | Có lớp ngày hết hạn ở quá khứ (EP2-09), thiếu biên tháng hiện tại. |
| TC-24 | Partial | Có độ dài mã 15/16/17 (KB-03 mục 4) nhưng thiếu mã/xác thực rỗng hoặc sai. |
| TC-26 | Partial | DT-12 có "hóa đơn không thuộc sở hữu" nhưng không nêu đổi mã trên URL/API và oracle 403. |

Nguyên nhân chung: (1) model flash-lite với một lần gọi cho cả 28 REQ có xu hướng bỏ REQ ít ví dụ trong prompt; (2) prompt v1 cho DT và PW ví dụ chưa đúng bản chất kỹ thuật nên sinh ra condition trùng EP/BVA (cả 16 dòng Reject-duplicate của v1.0 đều từ DT và PW); (3) các lượt bổ sung sinh lại nhiều condition đã có (v1.1: 34/58 dòng trùng, v2.0: 55/75 dòng trùng).

## Đề xuất bổ sung benchmark

Các condition Extra có căn cứ SRS/KB nhưng benchmark chưa có:

- REQ-SF-15 phụ phí hàng cồng kềnh: kiện 30 kg / 30,1 kg (BVA-13, 14), phụ phí không được miễn kể cả thành viên Vàng (PW-09, DT2-07) – KB-02 mục 4, BA RV-05.
- REQ-SF-15 thành viên Vàng miễn phí vận chuyển (PW-08, DT2-06) – KB-02 mục 3, KB-06, BA RV-01.
- REQ-SF-06 giới hạn trên mua sỉ 100 (BVA-08) và hành vi khi > 100 (BVA-09, Open Question – BA chưa trả lời).
- REQ-SF-21 COD bị tạm khóa sau 2 lần từ chối nhận hàng (DT2-11) – KB-03 mục 2.
- REQ-SF-13 mỗi phương thức hiển thị đúng trường của nó (DT13-01…05).
- REQ-API-02 truy cập tài nguyên người khác → 403 (EP2-15).
- Trạng thái đơn sau thanh toán Chờ xử lý → Đang giao → Đã giao / Đã hủy (ST-06…09) – KB-02 mục 5, 7; ngoài phạm vi Giỏ hàng & Checkout của SRS nên chỉ đề xuất nếu benchmark mở rộng phạm vi.
- TC-17 ghi "mâu thuẫn 300.000 vs 500.000": BA RV-01 đã chốt 500.000đ tính sau giảm giá, đề xuất cập nhật benchmark theo quyết định BA.
