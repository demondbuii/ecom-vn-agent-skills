# Schema và chỉ số

CSV UTF-8 có header chuẩn: `date,shop_id,campaign_id,campaign_name,spend_vnd,ads_revenue_vnd,ads_orders,impressions,clicks,daily_budget_vnd,source,exported_at`.

Ngày ISO YYYY-MM-DD; exported_at có giờ và múi giờ. Các số đã chuẩn hóa theo VND, không tự chia 100000. Ô số trống là chưa có dữ liệu; số âm, NaN, vô cực, tiền có dấu phân cách và số đếm thập phân bị từ chối. Input phải là campaign_day; báo cáo nhiều ngày một dòng hoặc snapshot giờ phải chuẩn hóa riêng. Không đoán ánh xạ cột nguồn.

- Khóa duy nhất: date + shop_id + campaign_id. Sai shop, trùng khóa hoặc thiếu khóa: dừng trước khi ghi đầu ra.
- ROAS = doanh thu quy gán Ads / chi Ads. Chi bằng 0 thì tỷ số chưa xác định, không ghi 0.
- CTR = click / lượt hiển thị. CPC = chi / click. CVR = đơn Ads / click. CPA = chi / đơn Ads. Mẫu số 0 hoặc thiếu đầu vào thì để trống.
- Tổng ROAS = tổng doanh thu / tổng chi từ cùng phạm vi đủ dữ liệu; không trung bình ROAS các dòng. Nếu thiếu số ở bất kỳ dòng nào của một chỉ số đầu vào, tổng chỉ số đó để null và nêu số dòng thiếu.
- Ads revenue không phải Shop GMV. Không tính TACOS nếu không có GMV shop cùng kỳ và cùng cơ sở; không cộng doanh thu Affiliate vào Ads.
- ROAS hòa vốn xấp xỉ 1 / tỷ lệ biên đóng góp trước Ads khi các chi phí và cơ sở doanh thu phù hợp. Không dùng biên lợi nhuận gộp thay cho biên đóng góp sau phí mà không giải thích.

Trạng thái chỉ là gợi ý kiểm tra: thiếu chỉ số, không phân phối, dưới hòa vốn, dưới mục tiêu, đạt mục tiêu hoặc chờ ngưỡng. Đạt ROAS mục tiêu không tự dẫn tới tăng ngân sách. Chỉ cân nhắc tăng khi đủ kỳ quan sát, tồn kho và trần người dùng duyệt; phải xem độ trễ quy gán và hiệu quả biên. Ngân sách ngày là mức đặt tại thời điểm lấy số, không cộng ngân sách các ngày thành trần hôm nay.
