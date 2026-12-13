# Helper tính toán cục bộ

scripts/procurement.py dùng Decimal để tính, không dùng số thực nhị phân để quyết toán. scripts/sheetio.py hỗ trợ xuất XLSX dạng văn bản/số an toàn, không thực thi công thức/macro.
Không cần API key, kết nối tài khoản hoặc tải gói. Dùng Python có sẵn; trên Windows thêm -X utf8. Nếu python chưa hoạt động trong PATH, có thể tìm Python đi kèm runtime Codex; không tự cài phần mềm.
Người dùng có thể gửi Excel/CSV/báo giá/ảnh chứng từ. Đọc và đối chiếu, dùng công cụ dữ liệu/bảng tính để chuẩn hóa sang JSON nội bộ khi phù hợp; không bắt người dùng tự viết JSON.
BOM/quy đổi, nguồn snapshot dùng chung, tên cột và số có dấu phân cách phải được xác minh trước. Helper không giải quyết các thiếu sót đó bằng suy đoán.

## Chạy
Từ thư mục skill:
    python -X utf8 scripts/procurement.py replenish assets/replenish-demo.json --out-dir ket-qua-ton-demo
    python -X utf8 scripts/procurement.py po assets/po-demo.json --out-dir ket-qua-po-demo

Các file demo là giả lập để kiểm thử, không phải dữ liệu doanh nghiệp hoặc thuế suất hiện hành.
Mỗi lần ghi ket-qua.json, chi-tiet.csv và ket-qua.xlsx vào thư mục được chỉ định. Mặc định từ chối ghi đè; chỉ dùng --overwrite khi người dùng thực sự muốn thay bản trước. Không cho ghi trùng tệp đầu vào/đi ra ngoài thư mục qua liên kết.
CSV được bảo vệ ô có dạng công thức; XLSX dùng ô văn bản cho chuỗi. Giao file tiếng Việt hoặc ánh xạ tên cột kỹ thuật sang tiếng Việt trước khi đưa vào quy trình công ty.
Exit code 2 khi đầu vào lỗi hoặc có vấn đề error; vẫn có thể có file dự thảo/chi tiết phần tính được để xem xét. Không coi có file hoặc exit code 0 là đã duyệt mua.

## replenish — trường chuẩn
Bắt buộc as_of ngày YYYY-MM-DD và pools là danh sách, mỗi pool + SKU chỉ một hàng.
Mỗi hàng:
- pool_id, sku, base_unit;
- stock_basis=physical_gross: physical_qty, reserved_qty, damaged_qty, sample_qty, other_hold_qty và deductions_disjoint=true sau khi đối chiếu;
- hoặc stock_basis=available_net và available_qty đã là ròng; không trừ tiếp;
- sold_qty (đã về đơn vị gốc), observed_days > 0; sales_window_representative=true nếu đã xác nhận kỳ bán phù hợp, nếu chưa chỉ gọi là kịch bản;
- lead_days, review_days, safety_qty, order_multiple_base > 0 và moq_base >= 0; các lượng gốc là số nguyên;
- calendar=calendar_days; lịch ngày làm việc cần chuẩn hóa riêng;
- incoming luôn có, [] khi đã xác nhận không có hàng đang về. Mỗi dòng có incoming_id, open_qty, status và eta nếu cần tính.
status=confirmed mới tính; cancelled/received loại khỏi incoming. ETA <= as_of cần kiểm tra nhập kho thực tế, ETA ngoài kỳ để riêng. Mã incoming trùng làm dòng pool đó không đủ cơ sở tính.

## po — trường chuẩn
Header: po_no, supplier, warehouse_id, currency, payment_terms, delivery_terms, order_date, currency_decimals (0..4), rounding=half_up_per_line.
Có thể thêm requested_arrival, budget_limit và declared_total để đối chiếu.
lines không rỗng. Mỗi dòng:
- line_id duy nhất, sku, product_name, purchase_unit, price_unit khớp purchase_unit, base_unit;
- qty > 0, quantity_step > 0, base_per_purchase_unit > 0; qty đúng bội quantity_step và sau quy đổi ra số nguyên đơn vị gốc;
- unit_price >= 0, unit_price_is_final=true sau kiểm tra báo giá bậc lượng/chiết khấu;
- currency khớp header; moq >= 0 đã được xác nhận;
- tax_mode=inclusive/exclusive/not_applicable và vat_rate 0..1 đã được cung cấp;
- quote_valid_until; declared_gross nếu có số cần đối chiếu;
- confirmed_arrival nếu nhà cung cấp đã chốt tới kho; hoặc lead_days, lead_calendar=calendar_days, lead_basis=order_date/payment_date/supplier_confirmed_date và lead_start_date khi cần.
charges luôn có; [] xác nhận không có ngoài dòng hàng. Mỗi khoản: name, net, vat_rate, currency. Không có cơ sở phân bổ thuế/chiết khấu cấp đơn thì không dùng helper để tự hoàn thiện.
Số chuẩn dùng dấu chấm thập phân, không có dấu tiền/ngăn nghìn. Thiếu để trống/null và ghi trạng thái, không thay bằng số 0. Helper chặn NaN/Infinity hoặc phạm vi số vượt khả năng hỗ trợ.

Giới hạn kỹ thuật: kỳ bảo phủ helper tối đa 3660 ngày và đầu vào tối đa 16 MiB; đây không phải quy tắc kinh doanh của sàn. Mô hình vượt phạm vi dùng công cụ phù hợp khác. Số tiền/ngày không hợp lệ phải được đối chiếu lại.

Nguồn thiết kế: ecom-po-build, xianglouw/ecom-agent-skills commit e9b7dd34576e3d03fca9a19087a9a5a408a5fe1e. Helper tính được viết lại cho mô hình nội địa; giữ LICENSE MIT và sheetio.py cục bộ từ nguồn đã rà soát.

## Nối đề xuất bổ sung vào PO
Hai chế độ độc lập nếu không truyền tham chiếu; po-demo.json và replenish-demo.json là ví dụ từng chế độ, không đại diện hai bước đã tự khớp.
Nếu lập PO từ đề xuất, thêm replenishment_reference gồm pool_id, sku, base_unit và target_base_qty cho lượng đã phân bổ vào PO này. Mỗi dòng PO có pool_id tương ứng. Nhiều nhà cung cấp/PO: phân bổ nhu cầu trước, không đưa toàn bộ lượng đề xuất vào từng PO.
Helper cộng base_qty theo pool/SKU/đơn vị và xuất purchase_comparison, báo thiếu/thừa/unmatched. Chênh được chấp thuận phải có quantity_difference_confirmed=true và difference_reason; vẫn giữ chênh lệch trong báo cáo.
Nếu dòng mang supplier hoặc warehouse_id, chúng phải khớp header. Không tự đổi nhóm kho dùng chung thành tên kho nhận khi chưa có ánh xạ.
Thông tin buyer, ship_to, recipient_contact, prepared_by, supplier_quote_id có thể được cung cấp vào header; helper giữ lại, không tự suy.
Ví dụ nối bước: assets/po-from-plan-demo.json đặt lượng theo đề xuất nhưng cố ý có ngân sách thấp; kết quả cần xem xét vượt ngân sách, không phải lỗi để bỏ chặn.
Bảng XLSX helper là bảng số và kiểm tra, không tự thay mẫu PO công ty. Khi được yêu cầu chứng từ hoàn chỉnh, dùng mẫu được giao và dữ kiện còn thiếu phải được đánh dấu.
