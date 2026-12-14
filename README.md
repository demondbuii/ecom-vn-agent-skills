# E-commerce VN Agent Skills

**Tám skill cho Codex phục vụ vận hành gian hàng tại Việt Nam: dữ liệu, phí, giá, quảng cáo, video, mua hàng và báo cáo.**

Bộ này tập trung vào công việc thực tế: tách sàn/shop, đối chiếu nguồn dữ liệu, tính toán có căn cứ và tạo tài liệu có thể kiểm tra. Phần điều phối, video và mua hàng dùng cho Shopee, TikTok Shop, Lazada; năm skill có tiền tố shopee-vn phục vụ riêng Shopee.

## Phát triển và điều chỉnh cho Việt Nam

Bản Việt Nam do **demondbuii** phát triển và điều chỉnh từ nền tảng mã nguồn mở: xây dựng quy trình và ví dụ bằng tiếng Việt; phân biệt dữ liệu theo sàn/shop, doanh thu Shop/Ads/Affiliate và kho dùng chung; bổ sung bảo vệ cho helper video; viết lại helper mua hàng và bổ sung tồn theo dữ liệu nội địa, kèm kiểm thử.

## Danh sách

| Skill | Công dụng |
|---|---|
| [ecom-vn-ops](skills/ecom-vn-ops/SKILL.md) | Chọn và nối những bước cần cho một yêu cầu nhiều phần |
| [shopee-vn-data-prep](skills/shopee-vn-data-prep/SKILL.md) | Chuẩn hóa, gộp dữ liệu, kiểm tra trùng và dòng lỗi |
| [shopee-vn-fee-check](skills/shopee-vn-fee-check/SKILL.md) | Đối soát phí, khoản khấu trừ và tiền thực nhận |
| [shopee-vn-pricing](skills/shopee-vn-pricing/SKILL.md) | Giá bán, hòa vốn và biên còn lại theo chi phí được cung cấp |
| [shopee-vn-ads-plan](skills/shopee-vn-ads-plan/SKILL.md) | Kế hoạch ngân sách và điều kiện đánh giá quảng cáo |
| [shopee-vn-performance-review](skills/shopee-vn-performance-review/SKILL.md) | Báo cáo Shop, Ads, Affiliate và hành động tiếp theo |
| [ecom-vn-video-creative](skills/ecom-vn-video-creative/SKILL.md) | Ý tưởng, hook, kịch bản, phân cảnh, phụ đề và tạo clip khi được giao |
| [ecom-vn-po-build](skills/ecom-vn-po-build/SKILL.md) | Đề xuất bổ sung tồn, đối chiếu báo giá và PO dự thảo |

Ảnh, tiêu đề và mô tả Shopee nằm trong [shopee-vn-skills](https://github.com/demondbuii/shopee-vn-skills). Có thể cài riêng từng thư mục; ecom-vn-ops kiểm tra năng lực hiện có và có hướng xử lý khi thiếu skill chuyên môn.

## Cài đặt

    git clone https://github.com/demondbuii/ecom-vn-agent-skills.git

Chép các thư mục skill cần dùng bên trong skills/ vào thư mục skill Codex:

- Windows: `$env:USERPROFILE\.codex\skills`
- macOS/Linux: `~/.codex/skills`

Không ghi đè skill trùng tên nếu chưa sao lưu/đối chiếu. Mở chat mới nếu danh sách chưa cập nhật. Các phần hướng dẫn dùng công cụ hiện có của Codex; helper tính toán cần Python 3.8+ sẵn có, dùng -X utf8 trên Windows. Không cần cài gói Python ngoài cho các helper trong kho.

## Ví dụ giao việc

    Dùng $ecom-vn-ops chuẩn hóa các file báo cáo này, giữ riêng từng sàn/shop, ghi ngày dữ liệu đầy đủ và đề xuất ba việc ưu tiên hôm nay.

    Dùng $shopee-vn-fee-check đối soát đơn đã quyết toán với điều khoản đúng kỳ, không tự điền phí chưa có nguồn.

    Dùng $shopee-vn-pricing so sánh giữ giá, thêm voucher và đổi giá; đánh dấu chi phí còn thiếu.

    Dùng $ecom-vn-video-creative viết ba hướng video từ ảnh và thông số đính kèm, mỗi hướng có bản riêng theo vị trí đăng trên từng sàn. Chỉ giao kịch bản.

    Dùng $ecom-vn-po-build tính lượng cần bổ sung từ tồn, bán và PO đang về; kiểm tra kho dùng chung và quy cách. Chưa gửi đơn.

## Nguyên tắc số liệu

- Doanh thu Shop, doanh thu Ads ghi nhận và Affiliate có thể trùng nhau; không cộng thành một tổng.
- Tách ngày chốt, định nghĩa chỉ tiêu và tiền tệ của từng nguồn; ô thiếu không tự thành 0.
- Phí/thuế phải có nguồn và cơ sở tính; không dùng mức trong ví dụ làm chính sách hiện hành.
- Thiếu giá vốn hoặc chi phí vận hành thì chưa gọi phần còn lại là lợi nhuận ròng.
- Tồn hiển thị nhiều sàn có thể cùng trỏ một kho; không cộng kho dùng chung nhiều lần.
- Bản PO là dự thảo; lượng/giá/thuế/ngân sách và chênh lệch với nhu cầu phải được kiểm tra.

## Tạo video và an toàn

Ý tưởng, kịch bản và prompt không cần API key. Kết nối tạo clip là lựa chọn riêng, chỉ dùng khi được giao và có quyền/phạm vi chi phí phù hợp.

Helper video mặc định chạy thử không mạng; bảo vệ nơi nhận khóa, chặn chuyển hướng/địa chỉ nội bộ, ràng buộc ảnh và đường dẫn, không tự gửi lại yêu cầu tạo clip sau lỗi mạng. Cấu hình provider/model kế thừa không chứng minh API hiện vẫn tương thích; chưa kiểm thử bằng tài khoản/API trả phí thật.

Helper dữ liệu, báo cáo và mua hàng xử lý cục bộ. Bộ skill không tự đăng bài, đổi giá, chuyển tiền, gửi PO, thay tồn hoặc mở tác vụ nền chỉ từ yêu cầu phân tích. Xem [SECURITY](SECURITY.md).

## Kiểm thử

Từ thư mục kho:

    python -X utf8 -m unittest discover -s tests -v

Bộ kiểm thử dùng dữ liệu giả lập và giả lập mạng, kiểm tra số học, ranh giới tệp/API, chế độ chạy thử, phụ đề, tiếp tục tạo clip và mẫu PO. Ca tạo symbolic link có thể bị bỏ qua nếu Windows không cấp quyền. Đây không phải kiểm định mọi API hay bảo đảm bảo mật tuyệt đối.

## Ghi nhận, giấy phép và phạm vi

Thông tin ghi nhận nằm trong [NOTICE](NOTICE.md). Thông báo bản quyền và giấy phép MIT của phần kế thừa được giữ trong tệp LICENSE của từng skill. Phần phát triển, kiểm thử và tài liệu bổ sung của bản Việt Nam được phân phối theo [MIT](LICENSE).

Dự án cộng đồng độc lập; không phải sản phẩm chính thức của các sàn hoặc OpenAI. Phát triển và duy trì bản Việt Nam: [demondbuii](https://github.com/demondbuii).
