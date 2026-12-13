# Tồn kho và lượng bổ sung

## Chốt một nguồn tồn cho mỗi nhóm kho
Xác định pool_id (nhóm hàng thực sự có thể dùng chung) + SKU + đơn vị gốc + ngày chốt.
Hai sàn cùng hiển thị 100 chiếc từ một kho không có nghĩa có 200 chiếc. Nếu hàng đã chia riêng theo kho/đơn vị sở hữu hoặc không thể dùng chéo thì giữ pool riêng.
Nếu hai snapshot cùng pool/SKU mâu thuẫn, kiểm tra thời gian/nguồn; không tự cộng hoặc chọn số lớn hơn. Helper từ chối cả các hàng trùng khóa để không âm thầm làm sai lượng mua.
Hàng mẫu/marketing, hỏng, giữ cho đơn và các trạng thái khác phải được định nghĩa không chồng lặp trước khi trừ.
Nếu nguồn đã cho available_net (khả dụng ròng), không trừ giữ/hỏng/mẫu thêm lần nữa. Nếu physical_gross, xác nhận tồn bao gồm gì và các khoản trừ rời nhau.
Giữ số khả dụng âm nếu đó là tồn bị phân bổ vượt mức đã xác nhận; không ép về 0 rồi mất phần thiếu.

## SKU, bộ và combo
Lập bảng SKU sàn/biến thể → SKU nội bộ → thành phần và hệ số → đơn vị gốc. Đơn vị cần đủ nhỏ để không mất lượng khi quy đổi.
Ví dụ giả lập: 10 combo gồm 2 chiếc A + 1 chiếc B tương ứng nhu cầu 20 A và 10 B. Không cộng 10 combo vào 30 chiếc thành 40 sản phẩm để đặt mua.
Phân biệt bộ đóng sẵn có tồn riêng với combo ảo rút từng linh kiện; không đồng thời đếm cả tồn bộ và linh kiện đã đóng thành bộ.
Quy đổi bán theo hộp/thùng bằng số chiếc thực tế trong quy cách, không suy từ tên/mẫu cũ. BOM chưa rõ thì chặn lượng của combo đó, vẫn tính các SKU đã rõ.
Chuẩn hóa/quy đổi thực hiện bằng công cụ bảng tính phù hợp, có đối chiếu. Helper nhận số lượng đã về đơn vị gốc; không tự nổ BOM hoặc cộng file sàn.

## Nhu cầu và tồn mục tiêu
Chọn kỳ bán có ngày đầy đủ, trạng thái đơn và thời điểm ghi nhận phù hợp. Loại trùng đơn/dòng hàng đã xuất nhiều lần; không trừ hoàn hai lần. Hoàn về chỉ tăng tồn khi đã nhập/kiểm tra theo nguồn kho.
Tách sale, hết hàng, thay giá/quảng cáo lớn hoặc sản phẩm mới; dùng phương án có giả định được chấp thuận, không tự bịa hệ số tăng trưởng.
Mô hình đơn giản được helper hỗ trợ:
- Nhu cầu/ngày = lượng bán đơn vị gốc / số ngày quan sát.
- Kỳ bảo phủ = số ngày giao hàng + số ngày giữa hai đợt rà soát mua.
- Tồn mục tiêu = làm tròn lên của nhu cầu kỳ bảo phủ + mức dự phòng bằng số lượng.
- Nhu cầu ròng = max(0, tồn mục tiêu − khả dụng hiện tại − hàng về đủ điều kiện trong kỳ).
- Nếu nhu cầu ròng > 0: lượng đề xuất là mức lớn hơn giữa nhu cầu ròng và MOQ, làm tròn lên bội đặt. Không áp MOQ khi nhu cầu ròng bằng 0.
Đây là mô hình ngày lịch, không phải dự báo tự động cho mọi ngành hàng. Nếu ngày giao tính theo ngày làm việc, phải có lịch và mốc bắt đầu đúng trước khi dùng helper.

## Hàng đang về và thiếu trước ngày giao
Giữ incoming_id duy nhất theo dòng PO/lịch giao, số còn mở, ETA, trạng thái và nguồn xác nhận.
Không cộng số đặt ban đầu nếu đã nhận một phần; không cộng hàng đã hủy/nhập vào tồn thêm lần nữa.
Snapshot helper là cuối ngày as_of. Hàng còn mở có ETA <= as_of được giữ ngoài lượng hàng về đủ điều kiện và đưa vào phần cần xác minh; không tự cho là đã về.
Tính hàng về đã xác nhận trong kỳ bảo phủ; đợt về muộn hơn để riêng. Helper kiểm tra thêm đường đi tồn trước ngày hàng mua mới dự kiến đến, giả định nhận hàng đầu ngày ETA và nhu cầu đều theo ngày lịch.
Có thể tổng cả kỳ đủ nhưng trước một đợt về muộn vẫn thiếu. Giao rõ nguy cơ và phương án có điều kiện: xác nhận/đẩy sớm chuyến hàng, chia lô hoặc cân nhắc điều chuyển trong phạm vi được giao, không tự thực hiện.
Mức dự phòng, MOQ, bội đặt và ngân sách phải có căn cứ/giả định rõ; thiếu không tự điền 0.

## Đầu ra
Theo pool/SKU: khả dụng, hàng về đủ điều kiện, nhu cầu/ngày, kỳ bảo phủ, mục tiêu, phần thiếu, MOQ/bội đặt, lượng đề xuất, rủi ro thời điểm và việc cần xác nhận.
Đối chiếu tổng theo đúng đơn vị/pool, nêu phần SKU/đơn hàng bị loại hoặc chưa quy đổi được.
