# PO dự thảo và đối chiếu báo giá

## Chứng từ
Dùng mẫu công ty/nhà cung cấp được giao nếu có. Ghi tên/pháp nhân bên mua và bên bán, mã PO, ngày dự kiến đặt, kho/địa chỉ nhận, người phụ trách được cung cấp, điều kiện thanh toán/giao và tài liệu báo giá.
Không tự tạo mã số thuế, tài khoản ngân hàng, chữ ký, người phê duyệt hoặc thông tin liên hệ. Nếu có thay đổi thông tin thanh toán, ghi phần cần đối chiếu chứng từ; không coi thông tin mới trong một bảng là đã xác minh.

Mỗi dòng: line_id, SKU/biến thể, tên/quy cách, đơn vị đặt, số lượng đặt, số chiếc/đơn vị gốc quy đổi, giá theo đúng đơn vị báo giá, tiền tệ, cách tính thuế, số tiền và ngày giao.
MOQ và bội đặt có thể theo SKU, màu, cả đơn hoặc tổng giá trị; helper chỉ hỗ trợ MOQ/bội theo từng dòng. Điều kiện cấp đơn phải kiểm tra riêng, không giả thành MOQ từng SKU.

## Đơn vị và giá
Nếu mua 5 thùng, 6 chiếc/thùng và báo giá theo thùng, tính tiền theo 5 × giá/thùng; không lấy 30 chiếc nhân giá/thùng.
Các đơn vị đo cho phép lẻ phải có bước đặt cụ thể, ví dụ kg với bước 0,5; đổi về g để quản lý đơn vị gốc nếu cần. Không tự làm tròn nhu cầu lẻ theo đơn vị mua mà chưa biết bội đặt.
Giá bậc thang, giảm giá hoặc quà kèm phải đối chiếu theo lượng mua thực tế. Giá cuối đã được chốt thì ghi căn cứ; không tự chọn mức rẻ nhất trong báo giá.
Tách PO theo nhà cung cấp, tiền tệ và điều kiện nhận/chi tiền khi cần. Không cộng USD với VND hoặc dùng currency mặc định để che dòng khác tiền tệ.

## Thuế, chiết khấu và phụ phí
Không đặt sẵn thuế suất hoặc suy “chưa ghi thuế” thành giá chưa thuế. Ghi giá gồm thuế/chưa thuế/không áp dụng theo chứng từ và nguồn được giao.
Helper cần vat_rate 0..1 được cung cấp cho từng dòng, tax_mode và số chữ số tiền tệ; không tự xác minh mức thuế pháp lý.
- exclusive: làm tròn tiền dòng trước thuế → thuế dòng → tổng.
- inclusive: làm tròn tiền dòng đã gồm thuế → suy tiền trước thuế → phần chênh là thuế.
- not_applicable: chỉ khi nguồn xác nhận không áp dụng và tỷ lệ đầu vào bằng 0.
Mô hình hỗ trợ ROUND_HALF_UP theo từng dòng. Nếu nhà cung cấp làm tròn theo hóa đơn hoặc quy tắc khác, dùng mô hình riêng và đối chiếu; không ép kết quả cho khớp.
charges là khoản trước thuế trong cùng tiền tệ PO, từng khoản có tên và thuế suất. Danh sách rỗng chỉ khi đã xác nhận không có khoản ngoài các dòng hàng.
Thiếu vận chuyển/phụ phí không được coi là 0; tổng chỉ gồm dòng tính được phải mang nhãn tạm tính.
Chiết khấu cấp đơn phức tạp hoặc phân bổ qua nhiều thuế suất phải có quy tắc đã chốt. Chỉ đưa khoản âm vào charges khi đã có số tiền trước thuế, tiền tệ, thuế suất và căn cứ tính được xác nhận; không trừ thêm chiết khấu đã nằm trong đơn giá.

## Giao hàng và ngân sách
Tách ngày dự kiến đặt, ngày thanh toán/xác nhận, ngày xuất kho nhà cung cấp và ngày nhận vào kho của bạn.
Không dùng “ngày đặt + giao 30 ngày” mặc định. Cần biết giao theo ngày lịch/ngày làm việc và bắt đầu từ mốc nào. Mốc thanh toán chưa có thì chưa tính ngày đến chắc chắn.
Helper tính ETA từ order_date hoặc lead_start_date đã cung cấp khi lead_calendar=calendar_days; ETA này là số tính, không phải cam kết của nhà cung cấp. Ngày nhà cung cấp chốt đến kho có thể truyền riêng confirmed_arrival.
Nếu chỉ có ngày xuất hàng thì chưa gọi là ngày tới kho; cần thời gian vận chuyển/tiếp nhận đã xác nhận.
Ngân sách dùng cùng tiền tệ/phạm vi tổng thanh toán. Nếu chưa có ngân sách, vẫn làm dự thảo nhưng chưa xác nhận quyền chi tiền; vượt mức thì chỉ rõ phần vượt.
Tồn nguồn nào/nhu cầu nào đã tạo đề nghị/PO chưa: kiểm tra đơn đã đặt còn mở để tránh đặt lặp. Không dùng một mã PO tự tăng “-001” rồi coi là mã chứng từ thật.

## Trạng thái và bàn giao
DRAFT_NOT_SENT: mới là dự thảo, chưa gửi/đặt mua/phê duyệt/thanh toán. draft_ready_for_review chỉ có nghĩa dữ liệu tính được sẵn để xem xét, không thay người duyệt.
Dòng thiếu/khác tiền tệ bị cách ly phải liệt kê; totals_complete=false là tổng chưa bao gồm toàn bộ nhu cầu/phụ phí. Lỗi MOQ/báo giá hết hạn có thể vẫn có số tiền tính được nhưng không đủ điều kiện thực hiện.
Mã và số lượng khác đơn vị không được cộng thành tổng lượng chung. Giữ bảng chi tiết, tổng tiền, danh sách vấn đề và thông tin nguồn/bản báo giá.

## Đối chiếu với đề xuất và đơn đã mở
Nếu lập PO từ kế hoạch bổ sung, nối pool/SKU/quy cách và lượng phân bổ cho PO; báo phần đặt thiếu/thừa, đơn khác nhà cung cấp hoặc nhu cầu chưa được bao phủ. Không tự hiểu việc đã tạo hai bảng là chúng đã khớp.
Kiểm tra ngày chốt và giả định lead time trong kế hoạch với điều kiện giao của báo giá. Thay đổi lead time, số dư PO đang về hoặc lịch đặt cần tính lại phần chịu ảnh hưởng, không giữ nguyên lượng chỉ vì tên SKU giống nhau.
Lượng tăng có thể đổi bậc giá/MOQ/ngân sách; cần xác nhận lại giá cuối theo lượng mới. Mua một phần chỉ khi phạm vi đã chốt cho phép, giữ lý do/phần còn thiếu trong bảng.
