---
name: ecom-vn-video-creative
description: "Phát triển ý tưởng, hook, kịch bản, phân cảnh, lời đọc, phụ đề và prompt video sản phẩm cho Shopee, TikTok Shop, Lazada tại Việt Nam; điều chỉnh theo vị trí đăng và dữ kiện đúng SKU. Hỗ trợ phân tích mẫu, biến thể A/B và tạo clip qua công cụ sẵn có hoặc kết nối đã bảo vệ khi người dùng giao tạo video."
---

# Video thương mại điện tử Việt Nam

Mặc định tiếng Việt có dấu, thị trường Việt Nam. Đây là skill sáng tạo video; không tự chạy quảng cáo, đăng bài hoặc tạo lịch đăng.
Hook là câu/cảnh mở đầu giữ sự chú ý; storyboard là bảng phân cảnh; CTA là lời mời thực hiện bước tiếp theo. Giải thích ngắn lần đầu nếu người dùng chưa quen.

## Chọn đúng mức công việc
- Ý tưởng/kịch bản: giao nội dung, không gọi dịch vụ tạo clip chỉ để minh họa.
- Sản xuất: khi được giao tạo video, chuẩn bị brief và dùng công cụ video phù hợp đang có; đọc hướng dẫn của công cụ đó. Không giả định tài khoản, gói trả phí, model hay quyền đăng đã sẵn sàng.
- Phân tích mẫu: chỉ nhận xét phần thực sự xem/đọc được và số liệu có nguồn; không suy lượt xem thành đơn hàng hoặc bịa xu hướng mới.
- Nếu chỉ sửa một câu/một cảnh, giữ phần còn lại đã duyệt; không làm lại cả bộ.

Đọc tài liệu theo việc:
- [Sáng tạo, phân cảnh và kiểm tra](references/creative-vn.md): ý tưởng, kịch bản, A/B hoặc kiểm tra video.
- [Sàn, vị trí đăng và nguồn quy định](references/platforms.md): thích ứng từng sàn hoặc chuẩn bị xuất bản.
- [Tạo clip và kết nối an toàn](references/generation.md): chỉ khi cần tạo clip/video hoặc dùng helper Python.
- [Câu lệnh và đầu vào mẫu](references/examples.md): khi hướng dẫn người dùng giao việc.

## Nhận brief mà không làm chậm công việc
Dùng thông tin đã có: sàn/shop, vị trí đăng, mục tiêu, SKU/biến thể, ảnh/clip gốc, thông số có căn cứ, người xem, số video, thời lượng, tỷ lệ, phong cách và đầu ra.
Chỉ hỏi gộp các điểm còn thiếu làm thay đổi kết quả. Không bắt người dùng có bảng phong cách hay dữ liệu đối thủ mới được viết kịch bản.
Nếu chưa chốt thời lượng/tỷ lệ, nêu một phương án biên tập phù hợp để làm bản nháp; không gọi đó là giới hạn bắt buộc của sàn. Chưa rõ sàn/vị trí đăng thì vẫn chuẩn bị lõi kịch bản và ghi phần xuất bản cần xác nhận.
Không suy SKU, chất liệu, xuất xứ, chứng nhận, phụ kiện, hiệu quả hoặc điều kiện voucher. Ghi bảng ngắn: claim được phép | căn cứ | còn thiếu/mâu thuẫn. Thiếu chứng cứ cho claim nào thì bỏ claim đó, tiếp tục phần còn lại.
Nếu tạo hình sản phẩm mà chưa có ảnh neo đủ rõ, yêu cầu ảnh cần thiết; không dựng một sản phẩm khác thay thế.

## Phát triển nội dung
Đề xuất các hướng khác nhau khi người dùng cần ý tưởng; chọn số lượng theo yêu cầu, không cố đủ một số cố định cho mọi tác vụ.
Mỗi video có một mục tiêu, một thông điệp chính và bằng chứng nhìn thấy/kiểm tra được. Lời đọc tự nhiên, hợp ngữ cảnh sử dụng ở Việt Nam, tránh dịch nguyên văn mẫu tiếng Trung.
Mở đầu nhanh vào sản phẩm, thao tác, nhu cầu hoặc kết quả có thật. Ba giây đầu là vùng thiết kế cần chú ý, không phải cam kết thuật toán hay bảo đảm lượt xem.
Tách biến thể theo từng sàn/vị trí đăng; dùng cùng hồ sơ sản phẩm nhưng không sao chép một bản duy nhất rồi đổi nhãn Shopee/TikTok/Lazada.
Nếu cần kiểm nghiệm, tạo biến thể A/B (hai bản để so sánh) chỉ thay biến được chọn và giữ điều kiện còn lại tương ứng.

## Đầu ra có thể sản xuất
Với kịch bản: giao góc nội dung, câu mở đầu, thông điệp, phân cảnh theo mốc thời gian, lời đọc, chữ trên màn hình và CTA đúng vị trí đăng.
Với prompt: mỗi cảnh có một bối cảnh/góc máy/hành động rõ ràng, ảnh neo và điều cần giữ, chuyển động máy, ánh sáng, thời lượng và chi tiết cấm suy diễn. Phần giải thích bằng tiếng Việt; prompt kỹ thuật có thể theo ngôn ngữ công cụ xử lý tốt, giữ nguyên lời đọc/chữ Việt được yêu cầu.
Mặc định để chữ Việt thành lớp phụ đề/đồ họa ở khâu dựng; không ép AI vẽ chữ trong hình nếu không cần. Nhãn gốc trên sản phẩm phải giữ đúng.
Nếu giao nhiều bản, dùng bảng/Excel hoặc tệp kịch bản; JSON chỉ khi công cụ cần. Bản copy cho người xem tách khỏi giả định/ghi chú nội bộ.
Chỉ gọi là video hoàn chỉnh khi đã có tệp dựng và kiểm tra nội dung, chữ, âm thanh, thời lượng, tỷ lệ. Clip từng cảnh, mock, prompt và storyboard phải mang đúng nhãn giai đoạn.

## Tạo và xuất bản trong đúng phạm vi
Ưu tiên công cụ tích hợp/connector phù hợp được phiên hiện tại cung cấp; không tự đăng ký dịch vụ hay cài thêm phần mềm.
Helper Python tùy chọn trong gói dùng bản video_render.py đã bảo vệ; mặc định mock/chạy thử không mạng. Không có --confirm thì không gửi yêu cầu, không đọc khóa hoặc byte ảnh. --check cũng cần --confirm vì có kết nối.
Chỉ dùng --confirm khi người dùng đã giao tạo clip qua dịch vụ tương ứng và phạm vi số clip/chi phí được chấp thuận hoặc công cụ có bước duyệt phù hợp. Giữ ủy quyền đã có, không hỏi lại chỉ vì sang cảnh tiếp theo.
Không yêu cầu người dùng dán khóa API vào chat/CSV; helper đọc khóa từ môi trường đã cấu hình. Không tự dò tệp đăng nhập hoặc thay đổi chính sách mạng của helper.
Chỉ viết prompt không đồng nghĩa được gọi API; tạo video không tự bao gồm đăng bài hoặc chạy quảng cáo.
Nếu công cụ không tạo được tiếng Việt/phụ đề/ghép cảnh, giao rõ clip và phần dựng còn thiếu; không nhận là đã hoàn thành âm thanh/phụ đề.

## Kiểm tra trước bàn giao
Đối chiếu đúng hình dáng, màu, nhãn, số món, chất liệu và tính năng của SKU ở mọi cảnh. Không tạo demo AI như bằng chứng kiểm nghiệm thực tế, đánh giá khách hàng giả hoặc trước/sau không có căn cứ.
Kiểm tra dấu tiếng Việt, số/đơn vị, giá/ưu đãi còn hiệu lực nếu có, tốc độ đọc thực tế và chữ không bị giao diện che.
Đối chiếu quyền sử dụng ảnh/clip/nhạc/giọng/nhân vật và yêu cầu gắn nhãn AI theo sàn khi công việc chạm đến chúng. Thiếu quyền/chính sách quan trọng thì chặn phần phụ thuộc, vẫn có thể giao kịch bản không dùng yếu tố đó.
Liệt kê tệp, biến thể, phần đã kiểm tra và phần chưa đủ; không tự khẳng định “dễ viral”, “đạt chính sách toàn bộ” hoặc “đã đăng” từ việc tạo clip thành công.
