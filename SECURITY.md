# Phạm vi an toàn và báo lỗi

Các helper dữ liệu/báo cáo/PO chỉ đọc đầu vào được chỉ định và ghi kết quả cục bộ. Không có dịch vụ tự chạy nền hoặc chức năng gửi PO/thanh toán.
Helper video có kết nối tùy chọn: API host/biến khóa cố định theo provider, TLS và IP công khai được kiểm tra, tải CDN ngoài không mang khóa, chặn chuyển hướng và ràng buộc ảnh/đường dẫn. Chạy thử không --confirm không gọi mạng; --check cũng cần --confirm.
Các ràng buộc không thay thế sandbox hệ điều hành, kiểm tra dịch vụ bên ngoài hoặc việc xác minh chính sách sàn. Không thay đổi chúng chỉ để một request chạy thành công.
Không đưa khóa vào chat, bảng, issue hoặc commit. Nếu phát hiện khóa thật đã công khai, thu hồi/thay khóa tại dịch vụ liên quan; không coi xóa dòng là đã xử lý toàn bộ lịch sử.
Dùng dữ liệu giả lập khi mở issue mô tả lỗi. Không tải đơn hàng, danh sách khách hàng, báo giá nội bộ hoặc tệp đăng nhập vào kho công khai.
Bản phát hành đầu được kiểm thử ngoại tuyến; chưa chạy với API trả phí hoặc tài khoản sàn thật. Các endpoint/model cấu hình có thể cần cập nhật sau khi đối chiếu tài liệu dịch vụ.
