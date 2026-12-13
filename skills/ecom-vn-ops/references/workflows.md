# Luồng điều phối và bàn giao

## Lựa chọn luồng
Không bắt mọi công việc phải đủ bảy bước hoặc gọi đủ tám skill Shopee. Những bước độc lập có thể chuẩn bị tiếp mà không mở rộng phạm vi tác vụ.

### A. Hằng ngày
1. Nhận báo cáo mới, tách sàn/shop/nguồn; kiểm tra ngày cuối đủ dữ liệu.
2. Làm sạch và đối chiếu tổng; giữ bảng lỗi/nguồn thiếu.
3. Báo cáo chỉ tiêu có thể so sánh; tách biến động thật với độ trễ/khác định nghĩa.
4. Xếp việc ưu tiên: thiếu hàng, biến động hiệu quả, lệch phí, nội dung cần sửa. Chỉ chạy nhánh sâu khi cần và đã nằm trong yêu cầu.
Ví dụ Affiliate chậm hơn Shop một ngày: báo cáo Shop đến ngày đủ, Affiliate giữ kỳ riêng; không xóa Shop để tất cả có cùng ngày và không suy Affiliate còn thiếu.

### B. Ra mắt sản phẩm hoặc chuẩn bị sale
1. Chốt SKU/biến thể, giấy tờ/dữ kiện và tồn khả dụng, ngân sách/đầu ra đã giao.
2. Kiểm tra phí và làm sạch dữ liệu liên quan; tạo mô hình giá/offer theo từng sàn.
3. Làm nội dung đúng sàn, đúng SKU; nếu giá chưa chốt, chuẩn bị bản không gắn giá.
4. Lập kế hoạch quảng cáo/khuyến mãi có ràng buộc ngân sách và tồn.
5. Nhánh mua hàng khi thiếu tồn; báo cáo sản phẩm sẵn sàng/chưa sẵn sàng.
6. Tổng hợp kết quả cụ thể, việc còn thiếu và phần thao tác ngoài sàn.
Không bắt sản xuất video hoặc lập PO cho SKU đã đủ nội dung và tồn.

### C. Đối soát quyết toán
Ghép đơn/chi tiết hàng/hoàn/quyết toán theo khóa đúng cấp → đối chiếu khoản thực nhận → so phí kỳ vọng theo điều khoản đúng kỳ → lập danh sách lệch và căn cứ.
Không ghép một dòng phí theo đơn vào mỗi dòng sản phẩm rồi cộng phí nhiều lần.
Chưa có điều khoản phí: vẫn tổng hợp khấu trừ thực tế, nhưng chưa kết luận thu sai.

### D. Bổ sung hàng
Chuẩn hóa SKU và quy cách → xác định tồn khả dụng/tồn chung nhiều sàn → tính nhu cầu theo tham số đã chốt → so báo giá → lập đề nghị mua/PO dự thảo.
Nếu chỉ giao phân tích tồn thì không tự chuyển sang đặt mua. Khi người dùng giao mua hàng, xác minh thông tin cần cho đúng đơn và tiếp tục theo phạm vi đã giao.

### E. Báo cáo tuần/tháng nhiều sàn
Chốt từ điển chỉ tiêu từng nguồn → dữ liệu chuẩn từng sàn/shop → so sánh kỳ đủ dữ liệu → ghép chỉ tiêu tương đương → kết quả/ngoại lệ/hành động.
Giữ file tổng hợp và bảng nguồn để truy nguyên. Cần dashboard/báo cáo live thì đọc mẫu và quyền công cụ hiện tại trước, không coi xuất Excel là đã cập nhật live.

## Bàn giao giữa các bước
Dùng bảng/đối tượng nội bộ ngắn, chỉ thêm trường cần cho tác vụ:

| Bàn giao | Thông tin giữ lại |
|---|---|
| Quy định → giá/quảng cáo/nội dung | Sàn/shop/ngành hàng, khoản phí hoặc quy tắc, cơ sở tính, thuế/trần/sàn, nguồn và hiệu lực |
| Dữ liệu → phân tích | Sàn/shop/nguồn, cấp dữ liệu, kỳ đủ dữ liệu, từ điển chỉ tiêu, khóa ghép, tiền tệ và đối chiếu tổng |
| Giá → nội dung/kế hoạch | SKU/quy cách, giá/offer đã chốt hoặc giả định, lợi ích có chứng cứ, khoản chi phí chưa có |
| Tồn → kế hoạch/mua hàng | Kho thực, hàng khả dụng, đã giữ/hàng về, phạm vi dùng chung, lead time và quy tắc dự phòng |
| Kế hoạch → thao tác/đánh giá | Đối tượng, trần ngân sách, lịch, chỉ tiêu/cửa sổ đánh giá, điều kiện và phạm vi được giao |
| Báo cáo → vòng kế tiếp | Kết quả có nguồn, giả thuyết chưa chứng minh, việc ưu tiên, tiêu chí đánh giá tiếp theo |

Với tác vụ dài, mỗi bước ghi trạng thái:
- ready: đầu vào đủ cho phần kết luận đã giao;
- partial: đã hoàn thành phần độc lập nhưng có dữ liệu/điều kiện chưa đủ;
- blocked: bước này cần đầu vào/ủy quyền/công cụ cụ thể trước khi làm tiếp.
Trạng thái blocked không tự áp cho mọi sàn hoặc mọi bước khác.

## Tiếp tục sau gián đoạn
Đọc lại kết quả/nguồn thực tế và phần người dùng đã đổi; không coi nhật ký cũ là bằng chứng dữ liệu còn mới.
Giữ kết quả còn hợp lệ; tính lại các bước chịu ảnh hưởng của thay đổi phí, giá vốn, tồn hoặc kỳ dữ liệu. Không ghi đè nguồn hoặc gọi lại thao tác đã gửi chỉ vì tác vụ bị gián đoạn.
Tệp tiến độ chỉ là tài liệu công việc trong thư mục được giao, không phải cập nhật memory, tự sửa skill hoặc tạo automation.

## Cách giao việc gọn
Thông tin hữu ích: mục tiêu + sàn/shop + kỳ/SKU + nguồn + ràng buộc + đầu ra. Người dùng có thể nói tự nhiên, không bắt đủ sáu đoạn.
Chỉ hỏi điều thiếu làm thay đổi quyết định; trước khi hỏi, đọc các nguồn liên quan được giao. Mặc định làm bản nháp/tính toán khi phạm vi mới chỉ là chuẩn bị, nêu rõ giả định không ảnh hưởng tính đúng.
