# Dữ liệu và khác biệt giữa các sàn Việt Nam

## Nguồn và quy tắc có thể thay đổi
Áp dụng cho Shopee VN, TikTok Shop VN, Lazada VN hoặc sàn khác được người dùng chỉ định; không mặc định tài khoản đã mở, đã có quyền hoặc mọi công cụ quảng cáo đều khả dụng.
Khi nhiệm vụ cần chính sách/giới hạn/tính năng hiện hành, kiểm tra trung tâm trợ giúp/đào tạo người bán của đúng sàn, thông báo trong tài khoản, hợp đồng hoặc điều khoản dịch vụ đúng shop. Ghi nguồn, ngày lấy, hiệu lực, sàn/thị trường và phạm vi.
Ưu tiên điều khoản áp dụng và sao kê thực tế của shop; nếu nguồn mâu thuẫn, giữ cả hai và xác minh phạm vi/phiên bản, không chọn mức phí thấp hơn cho kết quả đẹp.
Không nhúng sẵn tỷ lệ phí, số ký tự tiêu đề, cửa sổ quy đổi hay tên loại quảng cáo như một chân lý chung.

## Phân biệt phạm vi
Mỗi dòng/bảng cần giữ các trường có ý nghĩa:
- platform, market, shop_id hoặc tên shop đã xác nhận;
- nguồn Shop/Ads/Affiliate/quyết toán/kho và tệp/sheet/đường dẫn;
- thời gian bắt đầu-kết thúc, timezone, thời điểm xuất, ngày cuối đủ dữ liệu;
- cấp dữ liệu: ngày-shop, đơn, dòng hàng, SKU, biến thể, chiến dịch hoặc chứng từ;
- tiền tệ, đơn vị số lượng và định nghĩa chỉ tiêu.

Không cần ép mọi tác vụ có mọi trường; thiếu trường quyết định phép ghép/tính thì dừng đúng phép đó.
Shop A và Shop B không được tự gộp thành một shop. Tên sản phẩm gần giống không đủ làm khóa SKU giữa các sàn. Dùng bảng ánh xạ SKU nội bộ ↔ sàn/shop ↔ product/item/variation ID.
Sản phẩm bán theo bộ/combo cần số lượng quy đổi và BOM (danh sách thành phần bộ) nếu tính tồn/giá vốn theo chiếc.
Mặc định thời gian công việc theo Việt Nam; kiểm tra múi giờ thực tế của file trước khi chuyển ngày. Không coi báo cáo đã đủ hôm qua chỉ vì tải hôm nay.

## Doanh thu và báo cáo
Lập từ điển ngắn cho từng nguồn trước khi tổng hợp:
chỉ tiêu gốc | định nghĩa từ nguồn | cấp dữ liệu | hoàn/hủy đã trừ? | voucher/thuế/vận chuyển đã gồm? | ngày/cửa sổ ghi nhận.

GMV là tổng giá trị hàng bán theo định nghĩa nguồn; doanh thu thuần và tiền quyết toán là các khái niệm khác. Không tự xem GMV TikTok, Shopee và Lazada đã cùng cơ sở.
Doanh thu Ads/Affiliate thường là số được nguồn đó ghi nhận, có thể trùng với doanh thu shop. Không cộng Shop + Ads + Affiliate thành tổng doanh thu.
ROAS = doanh thu quảng cáo ghi nhận / chi tiêu quảng cáo: giữ nguyên cửa sổ ghi nhận, phạm vi và ngày dữ liệu; ROAS của hai sàn chưa chắc so sánh trực tiếp được.
Số đơn, lượt mua, sản phẩm bán, phiên truy cập và người truy cập có thể khác mẫu số; không đổi tên thành cùng chỉ tiêu khi chưa chứng minh tương đương.
NSV hoặc doanh thu thuần do người dùng dùng phải có công thức đã chốt. Chỉ số proxy (thay thế gần đúng) giữ nhãn riêng, không tự chuyển thành NSV xác nhận.
Tách số gốc từng sàn khỏi bảng hợp nhất. Chỉ cộng phần có cùng định nghĩa; phần chưa quy đổi được giữ bảng riêng và giải thích.
Ô trống là chưa có/không áp dụng/chưa xác định tùy nguồn; không đổi thành 0. Mẫu số 0 cho tỷ lệ là chưa xác định.

## Phí, giá và khuyến mãi
Mỗi khoản: tên, cơ sở tính, tỷ lệ/khoản cố định, theo đơn/món, thuế, trần/sàn/bậc phí, điều kiện tham gia, ngày hiệu lực và nguồn.
Phân biệt voucher shop/sàn, đồng tài trợ, chiết khấu sản phẩm, Affiliate, chi phí quảng cáo và logistics; không trừ khoản đã có trong doanh thu thuần/quyết toán lần nữa.
Không áp phí hoặc cơ sở tính của Shopee sang TikTok/Lazada; cũng không coi phí của hai shop cùng sàn là giống nhau.
COGS là giá vốn hàng bán. Thiếu COGS: chỉ tính phần trước giá vốn; thiếu chi phí vận hành: chưa gọi kết quả là lợi nhuận ròng.
Chi phí mua bằng ngoại tệ giữ nguyên nguồn và tỷ giá/ngày nếu chuyển VND. Không áp mặc định USD/lb, phí FBA, thuế nhập khẩu hoặc vận chuyển quốc tế cho bán nội địa.
Giá hòa vốn phải kiểm tra lại trên mô hình có đúng cơ sở phí và điều kiện khuyến mãi. Không dùng công thức cộng tỷ lệ khi các khoản tính trên mẫu số khác nhau.

## Nội dung và quảng cáo
Shopee: dùng skill Shopee hiện có sau khi đọc đúng đầu vào.
TikTok Shop/Lazada: lấy giới hạn trường, định dạng ảnh/video, yêu cầu công bố/chứng từ và hình thức bán/quảng cáo từ nguồn đúng sàn; không dùng trần tiêu đề hoặc template riêng Shopee.
Giữ ảnh/thông số đúng SKU, màu, số món, vật liệu và nhãn gốc. Phân biệt nơi sản xuất và quốc gia thương hiệu; không suy từ hình ảnh thành chứng nhận/công dụng.
Nội dung thêm bằng tiếng Việt theo brief; tên thương hiệu/model và nhãn gốc giữ đúng. Tạo ảnh chỉ khi nhiệm vụ có yêu cầu ảnh và nguồn neo cần thiết đã có.
Nghiên cứu từ khóa không có dữ liệu tìm kiếm thì gọi là đề xuất theo ngữ nghĩa, không bịa search volume hoặc bảo đảm thứ hạng.
Lập kế hoạch quảng cáo theo công cụ thực sự có trên tài khoản. Không giả định cơ chế chiến dịch, đấu thầu, live hoặc nội dung giữa sàn là giống nhau.
Thiếu dữ liệu sản phẩm chỉ chặn claim phụ thuộc; thiếu điều khoản ảnh hưởng giá/chi ngân sách thì để kết quả có điều kiện, vẫn có thể chuẩn bị bản mô tả độc lập.

## Tồn kho và mua hàng
Tách tồn sổ, tồn vật lý, đã giữ cho đơn, hỏng/cách ly, hàng mẫu, đang nhập và tồn hiển thị từng sàn. Không coi hàng chờ nhập/hàng mẫu là hàng khả dụng.
Xác minh các sàn dùng chung một kho hay kho riêng. Không cộng hai bảng hiển thị tồn của cùng kho thành tồn thực gấp đôi; không tự chuyển tồn.
Nhu cầu bổ sung cần tốc độ bán, giai đoạn đại diện, hàng khả dụng, đơn mua đang về, thời gian giao và quy tắc dự phòng đã chốt.
Dự thảo PO: SKU/quy cách, số lượng, đơn giá, tiền tệ, nhà cung cấp, thời gian giao, MOQ (số lượng mua tối thiểu), điều kiện thanh toán/giao nhận từ báo giá. Thiếu dữ kiện thì để trạng thái dự thảo, không tự gửi đơn.
