# Tạo clip và kết nối đã bảo vệ

## Chọn đường thực hiện
Ưu tiên công cụ video tích hợp hoặc connector đang có và phù hợp yêu cầu; khám phá năng lực, đọc skill của công cụ đó trước khi dùng. Không mặc định dịch vụ nào có quota/tài khoản hoặc tạo được mọi yêu cầu về tiếng Việt.
Nếu người dùng chỉ giao prompt/kịch bản, giao phần đó. Nếu giao video hoàn chỉnh, chọn công cụ có thể ghép cảnh, chèn chữ và âm thanh khi khả dụng; thiếu khả năng nào phải nêu rõ, không gọi bộ clip rời là video hoàn chỉnh.
Helper Python trong gói là lựa chọn bổ sung khi người dùng giao dùng dịch vụ tương ứng; không tự bật chỉ vì đã cài skill.

## Hồ sơ sản xuất
Giữ bảng video chính: asset_name, platform, placement, shop, SKU, phiên bản, thời lượng dùng, tỷ lệ, claim/nguồn và ảnh neo.
asset_name phải duy nhất theo SKU + sàn + vị trí + phiên bản, ví dụ DEMO001_SHOPEE_PDP_V1; không chứa đường dẫn. Không để hai video khác sàn ghi đè cùng mã.
Storyboard CSV/XLSX cho helper dùng các tên cột chuẩn sau:
- asset_name, shot_index (số nguyên), visual_prompt: bắt buộc.
- sku, product_name, site (VN), language (vi-VN), ratio, duration_s.
- shot_seconds: thời lượng dùng của cảnh; helper --duration là thời lượng clip được tạo. --use-shot-seconds hiện không làm clip ngắn hơn --duration.
- caption: chữ Việt dự kiến chèn; voiceover: lời đọc để dựng. Hai cột này không bảo đảm helper tự tạo phụ đề/âm thanh.
- first_frame: tên tệp hoặc đường dẫn ảnh trong --first-frame-dir.
- shot_type, timecode: tiện phân loại và dựng nếu có.
Thông tin platform/placement được giữ trong bảng video chính và mã asset; helper cũ không dùng chúng như giới hạn sàn.
[CSV minh họa ngoại tuyến](../assets/storyboard-demo.csv) chỉ dùng thử luồng, không có sản phẩm thật.

## Cách chạy
Dùng Python 3.8+ có sẵn; trên Windows thêm -X utf8. Không tự tải/cài runtime hoặc thư viện.
Từ thư mục skill, ví dụ chạy thử không mạng:
    python -X utf8 scripts/video_render.py assets/storyboard-demo.csv --provider mock --print-request --out preview.csv

Mô phỏng ngoại tuyến tạo tệp kiểm tra dạng .mock.txt, không phải video:
    python -X utf8 scripts/video_render.py assets/storyboard-demo.csv --provider mock --confirm --max-clips 1 --outdir mock-output --out mock-ledger.csv

Xem provider cấu hình sẵn:
    python -X utf8 scripts/video_render.py --list-providers

Kiểm tra khóa có kết nối, chỉ làm khi thuộc phạm vi được giao:
    python -X utf8 scripts/video_render.py storyboard.csv --provider [provider-da-chon] --check --confirm

Tạo clip thật cần provider/model/đầu vào/số clip và phạm vi chi phí đã được giao. Chỉ thêm --confirm trong phạm vi đó; bắt đầu nhỏ phù hợp yêu cầu, không tự tăng --max-clips vì còn quota.
scripts/providers.json là cấu hình kế thừa từ bản nguồn đã kiểm tra, không chứng minh model hoặc tham số hiện vẫn hoạt động. Kiểm tra tài liệu chính thức/quyền truy cập của dịch vụ trước khi tạo clip thật.
Các model có thời lượng/tỷ lệ/ảnh đầu vào khác nhau; kiểm tra khả năng thật, không hứa đầu ra mà công cụ không hỗ trợ.

## Phụ đề và âm thanh
Mặc định compose_prompt không thêm cột caption vào yêu cầu vẽ chữ; giữ chữ để chèn lúc dựng. Nếu người dùng muốn AI tạo chữ trực tiếp trong cảnh, có thể thêm --bake-captions sau khi kiểm tra nhu cầu. Vẫn phải soát dấu/chữ sau tạo.
Nếu người dùng tự viết chữ trong visual_prompt, helper không tự xóa nội dung đó; kiểm tra prompt trước khi gửi.
Helper chủ yếu tạo/tải clip từng cảnh, không phải bộ dựng/tổng hợp giọng Việt. Cần khâu dựng riêng cho timeline, phụ đề, nhạc, lời đọc và file xuất. Chỉ xuất SRT khi đã có mốc thời gian phù hợp và công cụ hỗ trợ.
Nhật ký nội bộ helper giữ tên cột gốc; khi bàn giao, xuất bảng tên cột tiếng Việt và giữ ánh xạ nếu cần. Giữ hồ sơ nguồn/clip nào đã dùng và trạng thái kiểm tra. Không tự đăng video/đổi liên kết sản phẩm từ yêu cầu tạo clip.

## Ranh giới bảo mật được giữ
- Chạy thử không --confirm không gọi mạng, đọc khóa hay byte ảnh; --check cũng cần --confirm.
- Khóa lấy từ biến môi trường đã có, không dán vào chat, CSV hay log.
- Giữ đúng máy chủ API và biến môi trường khóa theo provider; JSON không tự cấp quyền đổi nơi nhận khóa.
- Tải CDN bên ngoài không mang header API; chặn chuyển hướng và địa chỉ mạng nội bộ. TLS xác minh tên máy chủ, kết nối đến IP công khai đã kiểm tra.
- Ảnh chỉ PNG/JPEG/WebP trong thư mục được chỉ định, kiểm tra đuôi/chữ ký và kích thước; không nhận URL/data URI ảnh đầu vào.
- Không nhận đường dẫn vượt thư mục hoặc tên tệp Windows đặc biệt. Tải lỗi giữ nguyên tệp cũ.
- Không nới các kiểm tra để chạy cho bằng được. Nếu dịch vụ yêu cầu endpoint mới hoặc chuyển hướng, báo phần cần tích hợp/kiểm tra.

Các giới hạn này bảo vệ helper trước đầu vào/URL không tin cậy, không thay thế bảo vệ hệ điều hành hoặc kiểm tra bảo mật toàn bộ dịch vụ bên ngoài.

Nguồn helper: xianglouw/ecom-agent-skills, commit e9b7dd34576e3d03fca9a19087a9a5a408a5fe1e, bản vá bảo mật cục bộ ngày 13/12/2026; giữ LICENSE MIT.

## Tránh tạo clip trùng và chi phí lặp
Yêu cầu tạo clip không tự gửi lại khi lỗi mạng/timeout. Có thể dịch vụ đã nhận việc dù máy chưa nhận phản hồi: kiểm tra task ID/tài khoản trước khi chủ động thử lại. Truy vấn trạng thái vẫn có thể thử lại trong giới hạn.
Khi tiếp tục, truyền cùng --out trỏ tới nhật ký trước và giữ tệp clip hoàn tất; helper nhận đúng mã cảnh đã hoàn thành để bỏ qua. Không dùng --overwrite trừ khi người dùng thực sự muốn tạo lại. Đổi nội dung cần mã phiên bản mới để tránh bỏ qua nhầm bản cũ.
