# Thiết lập và vận hành

## Dữ liệu người dùng cung cấp

Tên và mã shop, link Sheet có quyền sửa, file Ads CSV/Excel, kỳ báo cáo và thời điểm xuất. Mục tiêu ROAS, ROAS hòa vốn và trần ngân sách chỉ nhập khi người dùng đã xác nhận. Nếu chưa biết biên đóng góp trước Ads, chưa tính ROAS hòa vốn; thiếu chi phí thì không kết luận có lời.

Mẫu trống `assets/SHOPEE-ADS-TEMPLATE.xlsx` do dự án này tạo mới; không có dữ liệu shop. Mỗi shop tạo một bản riêng. Các dòng 2–501 ở Dữ liệu và Phân tích đã được chuẩn bị; nếu vượt 500 dòng phải mở rộng công thức và vùng tổng hợp trước khi cập nhật.

## Các tab

- **Tổng quan:** hướng dẫn bắt đầu, kỳ chốt, số liệu tổng và giới hạn. Chọn một ngày ở Cấu hình; tổng chỉ bao gồm các dòng ngày này của đúng shop.
- **Cấu hình:** mã/tên shop, ngày báo cáo, ROAS mục tiêu, ROAS hòa vốn, trần shop và trần chiến dịch. Để trống số chưa biết. Chế độ mặc định Chỉ đề xuất.
- **Dữ liệu:** dữ liệu đã ánh xạ, một shop/ngày/chiến dịch. Các cột A:L lần lượt là ngày, shop_id, campaign_id, tên chiến dịch, chi, doanh thu Ads, đơn Ads, lượt hiển thị, click, ngân sách ngày, nguồn và thời điểm xuất. Mã phải là văn bản. Đơn vị số VND nguyên, không có dấu phân cách hàng nghìn trong CSV chuẩn.
- **Phân tích:** chỉ số và trạng thái từ Dữ liệu; cột công thức không dán dữ liệu đè lên.
- **Nhật ký:** thời điểm, shop, chiến dịch, tác vụ, trước, sau/đề xuất, lý do, người quyết và nguồn. Ghi đề xuất khác với đã thực hiện; xác nhận đã làm phải có đọc lại ngân sách thực tế.

## Khi ghi Google Sheets

Đọc metadata để lấy đúng tên tab và ID. Đọc vùng đích hiện tại rồi ghi batch nhỏ đúng phạm vi. Giá trị thô là số, ngày và văn bản theo schema; dùng chế độ RAW hoặc stringValue cho tên chiến dịch, không dùng USER_ENTERED với dữ liệu không tin cậy. Dòng trùng phải giải quyết trước; thay số của cùng khóa khi có bản xuất cập nhật, không cộng hai bản xuất chồng kỳ.

Sau ghi, đọc lại dữ liệu nguồn, công thức Phân tích và tổng ở Tổng quan; so với báo cáo helper. Kiểm tra dòng cuối có nằm trong vùng công thức. Không có số liệu là để trống, số 0 chỉ ghi khi nguồn xác nhận bằng 0. Không gộp Moriitalia, TikTok và La Fonte; skill này chỉ nhận Shopee Ads.

## Đầu ra helper

`python scripts/analyze_ads.py --input <csv> --config <config.local.json> --output-dir <thư mục mới>`

Đầu ra gồm `analysis.json` và `analysis.csv`. Helper yêu cầu thư mục chưa có hoặc đang trống, không ghi đè báo cáo cũ. Thử helper bằng dữ liệu giả lập trong tests trước khi dùng số thật. File CSV không thay cho toàn bộ workbook; dùng nó để đối chiếu hoặc ghi các vùng đã giao.
