# Kiểm thử bản đầu tiên

- 10 bài unittest dùng dữ liệu giả lập đã đạt: tỷ số và tổng có trọng số; thiếu khác 0; mẫu số 0; khóa trùng; sai shop; số âm/NaN/vô cực/định dạng tiền không hợp lệ; tách ngày; bảo vệ công thức CSV và không ghi đè; dữ liệu rỗng; từ chối bật tự thao tác bằng cấu hình.
- Validator skill-creator chuẩn của Codex: Skill is valid.
- Workbook được dựng bằng thư viện artifact-tool, kiểm tra ảnh xem trước của cả 5 tab.
- Công thức local và bản native Google Sheets cùng cho ROAS 4 từ chi 100000 và doanh thu Ads 400000. Xóa doanh thu làm ROAS để trống, bản native báo thiếu số liệu. Dữ liệu kiểm thử đã được dọn sạch khỏi template bàn giao.
- Bản Google Sheets riêng của người dùng được import thành file native, kiểm tra tab, công thức và múi giờ Việt Nam. Không công khai link Sheet riêng trong repository.
- Chưa kiểm thử thao tác giao diện hay thay đổi ngân sách trên tài khoản Shopee thật. Không có lịch hoặc thay đổi quảng cáo nào được tạo khi xây dựng bộ này. Kết nối trình duyệt của phiên làm việc lỗi khởi tạo nên chưa kiểm tra được giao diện Google-rendered trực tiếp.

Kiểm thử không bảo đảm mọi dữ liệu đầu vào hoặc mọi phiên bản giao diện/công cụ tương lai. Lưu bản xuất gốc và đối chiếu cùng kỳ trước khi dùng kết quả cho quyết định ngân sách.
