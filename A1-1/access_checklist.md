# A1-1 – Checklist truy cập + câu hỏi làm rõ phạm vi – LocNHB

> Theo `00_README.md` mục "Kiểm tra truy cập". Ghi kết quả thật khi tự mở từng link; ảnh chụp lưu ở `A1-1/evidence/`.

Ngày kiểm tra: 26/11/2026, khoảng 10:20 (UTC+7)
Mạng đang dùng:  (trình duyệt Chrome)

| Bước | Cách kiểm tra | Kết quả mong đợi | Kết quả thực tế | Đạt (Y/N) | Bằng chứng |
|---|---|---|---|---|---|
| 1 | Mở https://practicesoftwaretesting.com | Trang chủ Toolshop có danh sách sản phẩm | Trang chủ "Practice Software Testing - Toolshop - v5.0", có danh sách sản phẩm (Combination Pliers, Pliers, Bolt Cutters…) | Y | `A1-1/evidence/toolshop_home_2026-11-26.jpg` |
| 2 | Mở https://api.practicesoftwaretesting.com/status | JSON có `"app_name":"Toolshop"` | `{"version":"5.0","environment":"production","app_name":"Toolshop"}` | Y | Chưa chụp ảnh; kết quả ở cột "Kết quả thực tế" |
| 3 | Mở https://api.practicesoftwaretesting.com/products | JSON danh sách sản phẩm có `data`, `total` | JSON có `current_page`, `data` (9 sản phẩm/trang), `total` = 50 | Y | Chưa chụp ảnh; kết quả ở cột "Kết quả thực tế" |
| 4 | Mở https://api.practicesoftwaretesting.com/api/documentation | Trang Swagger | Trang "Practice Software Testing Swagger UI", Toolshop API 5.0.0 | Y | Chưa chụp ảnh; kết quả ở cột "Kết quả thực tế" |
| 5 | Mở https://api-with-bugs.practicesoftwaretesting.com/status | JSON `"app_name":"Toolshop"` | `{"version":"5.0","environment":"production","app_name":"Toolshop"}` | Y | Chưa chụp ảnh; kết quả ở cột "Kết quả thực tế" |
| 6 | Mở https://with-bugs.practicesoftwaretesting.com và https://v4.practicesoftwaretesting.com | Trang chủ hiển thị | with-bugs: "Toolshop - v5.0 with bugs", 9 sản phẩm; v4: "Toolshop - v4.0", 9 sản phẩm | Y | Chưa chụp ảnh; kết quả ở cột "Kết quả thực tế" |

Phương án dự phòng đã dùng (nếu có): không cần (6/6 đạt)

## Câu hỏi làm rõ phạm vi Giỏ hàng & Checkout

| # | Câu hỏi | REQ liên quan | Gửi BA ngày | Trả lời | Trạng thái |
|---|---|---|---|---|---|
| 1 | Phạm vi R1 có gồm phí vận chuyển (REQ-SF-15) không, khi UAT chưa triển khai? Kiểm ở mức thiết kế là đủ? | REQ-SF-15 | | | Open |
| 2 | Giá trên Toolshop là USD, SRS là VNĐ: kiểm quy tắc giá/ngưỡng ở mức logic (không so số tiền tuyệt đối) có được chấp nhận? | REQ-SF-04, 06, 15 | | | Open |
| 3 | Khi Toolshop khác SRS (vd giới hạn số lượng 1–10), oracle là SRS và chênh lệch ghi Open Question/defect – xác nhận đúng cách làm? | REQ-SF-03 | | | Open |
