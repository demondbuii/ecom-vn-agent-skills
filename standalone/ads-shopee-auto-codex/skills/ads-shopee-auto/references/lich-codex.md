# Lịch báo cáo trong Codex

Chỉ dùng công cụ lịch/automations hiện có khi người dùng yêu cầu lịch rõ ràng. Chốt shop, Sheet, nguồn, múi giờ, nhịp chạy và điều kiện dừng. Không dùng cron của Claude, không hứa máy chủ chạy 24/7. Khả năng chạy phụ thuộc tài khoản, máy và phiên trình duyệt/connector thực tế.

Nội dung lịch mẫu:

> Dùng $ads-shopee-auto cho cấu hình cá nhân được người dùng chọn. Kiểm tra đúng shop và kỳ theo Asia/Ho_Chi_Minh. Đọc dữ liệu bằng connector hoặc giao diện được hỗ trợ, đối chiếu và cập nhật dữ liệu, phân tích, tổng quan, nhật ký vào Sheet đích. Chỉ báo cáo và đề xuất; không đổi ngân sách hoặc đọc thông tin đăng nhập. Nếu mất phiên, sai shop hoặc số liệu không đầy đủ, dừng phần phụ thuộc và thông báo lý do. Không điền dữ liệu thiếu bằng 0, không cộng các snapshot cộng dồn. Nêu thời điểm nguồn và chênh lệch còn lại.

Lịch không có người giám sát thì bỏ qua phần cần phê duyệt; ghi chưa thực hiện. Không tự đặt lại ngân sách lúc nửa đêm. Dừng lịch khi người dùng yêu cầu và xác minh trạng thái bằng công cụ lịch; không tác động chiến dịch Shopee.
