# Câu lệnh và dữ liệu cần cung cấp

## Bổ sung tồn đa sàn
Dùng $ecom-vn-po-build tính lượng cần bổ sung cho Shopee, TikTok Shop và Lazada từ file tồn, bán và đơn mua đang về. Xác định kho dùng chung trước khi cộng, tách hàng giữ/hỏng/mẫu và đổi bộ/combo về SKU gốc. Giao Excel theo kho/SKU, chỉ rõ nguy cơ thiếu trước ngày hàng về. Mức dự phòng và kỳ bảo phủ dùng theo file chính sách đính kèm; thiếu thì nêu để tôi chốt.

Đầu vào hữu ích: snapshot tồn có thời điểm, mã kho/nguồn dùng chung, bảng SKU/BOM, bán theo kỳ và trạng thái, PO còn mở/ngày dự kiến về, mức dự phòng và chu kỳ rà soát.

## So báo giá
Dùng $ecom-vn-po-build so sánh các báo giá này cho cùng nhu cầu mua. Chuẩn hóa đơn vị, quy cách, giá gồm/chưa thuế, vận chuyển, MOQ, bội đặt, hiệu lực và giao hàng. Khoản chưa đủ căn cứ để riêng; không tự chọn báo giá rẻ nhất nếu điều kiện khác nhau.

## Lập PO dự thảo
Dùng $ecom-vn-po-build lập PO dự thảo theo mẫu công ty từ nhu cầu đã chốt và báo giá đính kèm. Kiểm tra đơn vị chiếc/thùng/bộ, thuế, tiền tệ, tổng tiền, ngân sách và ngày đến kho. Đánh dấu chỗ còn thiếu; chưa gửi đơn hoặc thanh toán.

Đầu vào hữu ích: bên mua/bên bán và mẫu công ty, SKU/quy cách/lượng, báo giá còn hiệu lực, điều kiện thuế/phụ phí/giao/thanh toán, kho nhận, ngày cần hàng và ngân sách nếu có.

## Kiểm tra tránh mua trùng
Dùng $ecom-vn-po-build đối chiếu đề nghị mua này với PO đã đặt còn mở, hàng đã nhận và lượng bán mới. Chỉ ra nhu cầu nào đã được bao phủ, phần còn thiếu và đề xuất sửa lượng. Giữ số gốc để đối chiếu, không tự sửa PO đang thực hiện.
