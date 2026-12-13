---
name: shopee-vn-pricing
description: "Mô phỏng giá bán, mức hòa vốn và biên còn lại cho SKU Shopee Việt Nam từ giá vốn, phí, voucher, Affiliate, quảng cáo và chi phí đã xác nhận."
---

# Giá bán và biên còn lại Shopee Việt Nam

Đọc [quy ước Shopee VN](references/shopee-vn.md).
Dùng VND khi đầu vào là VND. Không áp công thức vận chuyển xuyên biên giới USD/lb của bộ gốc cho hàng bán nội địa.
Thu thập giá vốn từng SKU, quy cách bộ, giá thực bán, voucher shop/sàn, từng phí và cơ sở tính, hoàn hàng, đóng gói, logistics shop chịu, quảng cáo/Affiliate và chi phí vận hành nếu yêu cầu lợi nhuận ròng.
Giá/chi phí thiếu giữ là chưa biết. Người dùng cho giả định thì nêu và làm thành tham số có thể sửa; không biến giả định thành dữ liệu thực tế.

## Tính và so sánh
- Lập mô hình dòng tiền một đơn/SKU theo cơ sở phí đã xác nhận; tránh trừ voucher/hoàn hàng hai lần.
- Tính tiền còn lại, biên trên đúng mẫu số và giá hòa vốn; thể hiện cả giá niêm yết lẫn giá thực thu nếu khác.
- Chỉ dùng công thức đóng giá = tổng chi phí cố định / (1 - tổng tỷ lệ - biên mục tiêu) khi mọi tỷ lệ cùng cơ sở giá bán, không có trần/sàn hoặc bậc phí. Nếu có điều kiện khác, giải trực tiếp trên mô hình bảng và kiểm tra lại tại giá đề xuất.
- Chi phí vận hành phân bổ theo quy tắc người dùng chốt. ROAS hòa vốn chỉ có nghĩa khi doanh thu và chi phí quảng cáo cùng định nghĩa/kỳ.
- Tạo các kịch bản có ý nghĩa: giữ giá, thay voucher hoặc đổi giá; không tự thay tỷ lệ phí đã xác minh giữa các kịch bản.

Dùng công cụ bảng tính được môi trường hỗ trợ; xuất workbook có công thức/giả định sửa được, kiểm tra tổng và giá hòa vốn bằng cách thay ngược vào mô hình.
Giao giá đề xuất, điều kiện áp dụng, phần chi phí còn thiếu và các SKU không đủ dữ kiện. Không thay giá đang bán từ yêu cầu tính toán.
