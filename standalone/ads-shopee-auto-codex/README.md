# Shopee Ads Auto for Codex

**Theo dõi Ads rõ số, cập nhật Sheet theo shop, đề xuất ngân sách có căn cứ.**

Bộ skill được viết mới cho quy trình cá nhân của **Bùi Hoàng / [demondbuii](https://github.com/demondbuii)** và có thể cấu hình lại cho người vận hành Shopee Việt Nam. Dùng Codex với file xuất Seller Center, Google Sheets và công cụ trình duyệt sẵn có.

## Làm được gì?

- Chuẩn hóa CSV theo ngày/chiến dịch; kiểm tra sai shop, trùng khóa, số thiếu và đơn vị tiền.
- Tính ROAS, CTR, CPC, CVR, CPA; giữ doanh thu Ads riêng với GMV shop và Affiliate.
- Cập nhật workbook có Tổng quan, Cấu hình, Dữ liệu, Phân tích, Nhật ký.
- Đề xuất việc cần kiểm tra theo mục tiêu và trần người dùng đặt; không tự suy đoán mức chi.
- Chuẩn bị lịch báo cáo bằng công cụ lịch của Codex khi được yêu cầu.

“Auto” ở đây là tự động hóa chuẩn hóa, tính toán và quy trình báo cáo khi Codex được chạy với công cụ phù hợp. Cài skill không tự tạo lịch hoặc vận hành quảng cáo liên tục.

## Bắt đầu

1. Tải bản ZIP của bộ skill hoặc mở thư mục `standalone/ads-shopee-auto-codex` trong kho lưu trữ. Chép thư mục `skills/ads-shopee-auto` ở đây vào thư mục skills cá nhân của Codex (`~/.codex/skills/`), rồi mở phiên mới.
2. Tải [workbook mẫu](skills/ads-shopee-auto/assets/SHOPEE-ADS-TEMPLATE.xlsx), import lên Drive thành Google Sheets. Tạo một bản riêng cho mỗi shop và điền các ô trống trong Cấu hình.
3. Sao chép `config.example.json` thành `config.local.json` ngoài repository công khai. Điền shop và Sheet cá nhân; mục tiêu/trần chưa chốt thì để null.
4. Gửi file Ads xuất từ Seller Center và câu lệnh bên dưới. Kết nối Google Drive hoặc trình duyệt tương thích nếu cần cập nhật trực tiếp.

```text
Dùng $ads-shopee-auto cho shop [tên/mã], Sheet [link của tôi],
kỳ [ngày], dữ liệu [file đính kèm].
Kiểm tra và đối chiếu số trước khi cập nhật các tab.
Chỉ đề xuất ngân sách, nêu rõ dữ liệu còn thiếu.
```

Helper cục bộ dùng Python 3.10+, chỉ thư viện chuẩn:

```sh
python skills/ads-shopee-auto/scripts/analyze_ads.py --input normalized.csv --config config.local.json --output-dir reports/run-01
python -m unittest discover -s tests -v
```

Schema nằm trong [tài liệu dữ liệu](skills/ads-shopee-auto/references/so-lieu.md). Không đưa CSV thật, cấu hình cá nhân hoặc URL Sheet riêng lên GitHub.

## Quyền và giới hạn

Không đọc cookie, token hoặc mật khẩu; không gọi API nội bộ Shopee. Helper không mở kết nối mạng. Thay đổi ngân sách chỉ có thể thực hiện bằng công cụ bên ngoài khi người dùng giao rõ và đáp ứng xác nhận của công cụ. Mặc định là báo cáo và đề xuất; không có cơ chế tự cấp quyền qua ô Sheet.

Tính năng Google Sheets, trình duyệt và lịch cần môi trường Codex có các công cụ tương ứng. Chưa kiểm thử thao tác với tài khoản quảng cáo thật; kiểm thử helper và mẫu sử dụng dữ liệu giả lập. Không bảo đảm doanh thu, lợi nhuận hay khả năng chạy khi máy/phiên công cụ ngắt.

## Nguồn gốc và giấy phép

Đây là triển khai mới từ yêu cầu công việc của người dùng. ZIP tham khảo của bên thứ ba không có giấy phép phân phối kèm theo; dự án này không đóng gói lại ZIP, không sao chép mã API/cookie, lời hướng dẫn hay sheet của tác giả đó. Không tuyên bố quyền sở hữu bản gốc. Nội dung và mã mới trong repository này được phát hành theo [MIT](LICENSE). Không liên kết hoặc được Shopee hay OpenAI bảo trợ.

## English

A newly authored Codex skill for Vietnam Shopee Ads operations: validate daily campaign exports, calculate attributable advertising metrics, update a five-tab Google Sheets workflow and prepare budget recommendations. Each shop has its own configuration. Python helpers run locally with no network access or third-party packages.

Install `skills/ads-shopee-auto` into your Codex skills directory and start a new session. Import the included XLSX template into Google Sheets, provide your verified shop/date/source, and invoke `$ads-shopee-auto`. Browser, Drive and scheduling features require compatible tools. No cookie extraction, private Shopee API calls, background service or autonomous budget changes are bundled. The original third-party ZIP is not redistributed. Newly authored files are MIT-licensed.
