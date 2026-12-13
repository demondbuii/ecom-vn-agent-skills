---
name: shopee-vn-performance-review
description: "Lập báo cáo ngày, tuần hoặc tháng và phân tích hiệu suất Shop, Ads, Affiliate Shopee Việt Nam theo shop, SKU, chiến dịch và kỳ dữ liệu đã đối chiếu."
---

# Báo cáo hiệu quả vận hành Shopee

Đọc [quy ước Shopee VN](references/shopee-vn.md).
Xác định shop và ngày chốt của từng nguồn. Không mặc định tất cả đã đủ D-1. Chỉ cộng khi cùng chỉ tiêu, tiền tệ, cấp dữ liệu và phạm vi; loại nguy cơ đếm trùng trước khi tổng hợp.
Với từng nguồn, kiểm tra tổng gốc; phân biệt GMV, doanh thu thuần, doanh thu quảng cáo ghi nhận, hoàn/hủy và tiền quyết toán. Công thức AOV (giá trị đơn trung bình), tỷ lệ chuyển đổi và mẫu số phải ghi rõ.
Tính ROAS từ tổng doanh thu Ads/tổng chi tiêu, không lấy trung bình các ROAS dòng. Tương tự CTR từ tổng click/tổng hiển thị; mẫu số 0 là không xác định, không tự đổi thành 0.
So sánh kỳ đủ dữ liệu, độ dài/giờ chốt tương ứng; tách biến động mùa sale khỏi xu hướng thông thường.

## Công cụ cục bộ
scripts/roi_review.py hỗ trợ tổng hợp Ads theo các cột chuẩn, --compare và --group-by. Xem --help và ánh xạ đầu vào thực tế trước khi chạy. Dùng --currency VND khi dữ liệu là VND.
Các cột lợi nhuận của mô hình gốc chỉ trừ những khoản đã được cung cấp; không phải lợi nhuận ròng Shopee đầy đủ. Không đưa những cột này vào file gửi người dùng nếu thiếu phí/giá vốn/chi phí vận hành; hoặc đổi nhãn thành chỉ tiêu tạm tính, ghi rõ từng khoản đã/ chưa trừ.
Không dùng doanh thu toàn shop để tính ROAS như doanh thu Ads. Khi nguồn chỉ ở cấp ngày/shop, không ghép sang cấp chiến dịch bằng phép nhân hoặc tự phân bổ.
Nếu dữ liệu không phù hợp mô hình script, dùng công cụ bảng tính sẵn có thay vì ép cột khác định nghĩa.
Hướng dẫn kỹ thuật: [roi-review.md](references/roi-review.md).

## Bàn giao
Viết theo thứ tự kết quả → yếu tố giải thích có bằng chứng → điểm chưa rõ → hành động ưu tiên cho kỳ tới. Không biến tương quan thành nguyên nhân chắc chắn.
Giao file và nhận xét tiếng Việt, kèm phạm vi dữ liệu/cutoff, đối chiếu tổng, công thức và chi phí thiếu. Không tự ghi báo cáo lên bảng live hoặc đổi quảng cáo nếu yêu cầu chỉ là phân tích.
