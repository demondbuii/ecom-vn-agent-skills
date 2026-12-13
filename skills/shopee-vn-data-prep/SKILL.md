---
name: shopee-vn-data-prep
description: "Làm sạch, gộp và chuẩn hóa bảng xuất Shop, Ads và Affiliate Shopee Việt Nam; kiểm tra khóa trùng, ngày, tiền và dữ liệu thiếu trước khi báo cáo."
---

# Chuẩn hóa dữ liệu vận hành Shopee

Đọc [quy ước Shopee VN](references/shopee-vn.md) trước khi xử lý nguồn mới.
Xác định shop, nguồn, cấp dữ liệu và kỳ báo cáo. Lập ánh xạ tên cột từ file thực tế; không tự coi tên gần giống là cùng chỉ số.
Giữ bản gốc, ghi kết quả sang thư mục riêng. Khi ghép nguồn khác cấp, tổng hợp về cùng cấp trước; kiểm tra quan hệ một-nhiều để tránh nhân doanh thu.
Chốt khóa loại trùng với dữ liệu: đơn có thể cần shop + order_id + item_id + variation_id; báo cáo ngày có thể cần shop + date + source. Chỉ dùng ví dụ nếu các trường đó tồn tại và xác định đúng một hàng.
Không thay ô thiếu bằng 0. Cách đọc tỷ lệ, số tiền và ngày phải được xác nhận qua mẫu đầu vào.

## Công cụ cục bộ
scripts/clean_table.py và scripts/sheetio.py đọc CSV/TSV/XLSX và xuất bảng cục bộ. Đọc --help khi chọn tham số; ví dụ:
    python -X utf8 scripts/clean_table.py input.xlsx --sheet "Sheet1" --header-row 1 --out-xlsx clean.xlsx --quarantine errors.csv

Tên sheet chỉ là minh họa. Truyền --map, --require và --dedupe-on theo bảng ánh xạ/khóa đã xác minh; không để khóa mặc định của script quyết định việc loại đơn.
Cơ chế đọc Excel không thực thi macro/công thức. Giá trị công thức không có cache phải được xem là dữ liệu thiếu, không coi 0.
Hướng dẫn kỹ thuật chi tiết: [data-prep.md](references/data-prep.md).

## Giao kết quả
Giao bảng sạch, bảng dòng cần kiểm tra và đối chiếu số dòng/tổng tiền trước-sau. Nêu nguồn/ngày cập nhật, phần thời gian còn thiếu và quy tắc đã áp dụng.
