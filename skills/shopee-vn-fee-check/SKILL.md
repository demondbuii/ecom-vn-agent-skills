---
name: shopee-vn-fee-check
description: "Kiểm tra phí Shopee Việt Nam, khoản quyết toán và tiền thực nhận từ bảng xuất/điều khoản của shop; chỉ ra phí chưa có căn cứ và sai lệch từng đơn."
---

# Đối chiếu phí và tiền thực nhận Shopee

Đọc [quy ước Shopee VN](references/shopee-vn.md).
Ưu tiên đối soát khoản khấu trừ thực tế từ dữ liệu quyết toán; bảng phí dùng để tính kỳ vọng, không thay thế sao kê.
Lập bảng cho từng phí: tên | cơ sở tính | tỷ lệ/khoản cố định | thuế đã gồm/chưa gồm | trần/sàn | thời gian áp dụng | shop/ngành hàng | nguồn.
Không cộng các tỷ lệ vào một số duy nhất nếu cơ sở tính khác nhau. Phí tính theo đơn không nhân thêm số lượng món; phí theo món không gộp thành phí theo đơn. Mỗi mức trần/sàn áp đúng phạm vi.
Tách hoa hồng, thanh toán, chương trình dịch vụ, Affiliate, logistics và điều chỉnh khác theo tên khoản thực tế; kiểm tra khoản trùng/đã gồm trong số quyết toán.
Dùng công cụ bảng tính sẵn có để tạo bảng từng đơn: doanh thu theo cơ sở đã chốt, từng khoản phí kỳ vọng, phí thực tế, chênh lệch và nguyên nhân. Không tự tải bộ tính phí bên ngoài.
Nếu thiếu nguồn/định nghĩa phí thì đánh dấu chưa đủ cơ sở, vẫn tổng hợp được khoản thực tế đã có.
Thiếu COGS chỉ gọi kết quả là tiền còn lại trước giá vốn hoặc tiền thực nhận, không gọi lợi nhuận.

Giao file chi tiết + tổng hợp theo shop/kỳ, danh sách đơn lệch và những điều khoản cần kiểm tra. Không gửi khiếu nại hoặc sửa thiết lập shop chỉ từ yêu cầu phân tích.
