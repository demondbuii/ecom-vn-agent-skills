# E-commerce VN Agent Skills — Bài giới thiệu / Introduction

## Tiếng Việt

File báo cáo khác cột, tiền quyết toán khó đối chiếu, voucher chưa rõ hòa vốn, tồn kho nhiều sàn dễ cộng trùng. Đây là những việc lặp lại tôi muốn AI hỗ trợ theo một luồng rõ ràng.

Tôi phát triển và điều chỉnh E-commerce VN Agent Skills cho người vận hành e-commerce Việt Nam. Tám skill có thể cài riêng, gọi riêng hoặc nối thành quy trình:

- Điều phối: chọn bước cần làm và dữ liệu cần bàn giao.
- Phí: đối soát khấu trừ, tiền thực nhận và khoản lệch.
- Dữ liệu: chuẩn hóa bảng, kiểm tra dòng trùng và lỗi.
- Giá: so sánh giá, voucher và mức hòa vốn.
- Video: ý tưởng, câu mở đầu, phân cảnh và prompt.
- Quảng cáo: ngân sách, kỳ theo dõi, điều kiện điều chỉnh.
- Mua hàng: kiểm tra kho dùng chung, đề xuất bổ sung, PO dự thảo.
- Báo cáo: tách nguồn doanh thu, so kỳ và đề xuất việc tiếp theo.

Luồng tham chiếu: phí + dữ liệu → giá → nội dung → quảng cáo → mua hàng khi cần → báo cáo. Một yêu cầu đơn lẻ chỉ chạy phần cần thiết.

Đầu ra là bảng/tệp và kết luận có căn cứ. Các công cụ dữ liệu, báo cáo và mua hàng có hỗ trợ Excel; thông tin thiếu và dòng cần kiểm tra được chỉ rõ.

Phần tôi phát triển cho Việt Nam: quy trình tiếng Việt, kiểm tra doanh thu trùng nguồn và kho dùng chung, bảo vệ bổ sung cho video, viết lại công cụ mua hàng/bổ sung tồn kèm kiểm thử.

Năm skill tập trung Shopee; điều phối, video, mua hàng còn dùng cho bối cảnh TikTok Shop và Lazada.

https://github.com/demondbuii/ecom-vn-agent-skills

Phát triển trên nền tảng mã nguồn mở; ghi nhận và giấy phép nằm trong kho. Người vận hành kiểm tra trước khi chốt hành động.

---

## English

Mismatched exports, unclear settlement deductions, vouchers without a break-even check and shared inventory counted twice: recurring work needs a clear workflow.

I developed and adapted E-commerce VN Agent Skills for ecommerce operators in Vietnam. Eight skills can be installed independently, used individually or connected:

- Orchestration: select steps and hand-off inputs.
- Fees: reconcile deductions, receipts and differences.
- Data: normalize tables and check duplicates and invalid rows.
- Pricing: compare prices, vouchers and break-even.
- Video: concepts, hooks, storyboards and prompts.
- Ads: budgets, observation periods and review conditions.
- Purchasing: shared-stock checks, replenishment and draft POs.
- Review: separate revenue sources, compare periods and set priorities.

Reference flow: fees + data → pricing → content → ads → purchasing when needed → review. A single job runs only the relevant steps.

Deliverables are reviewable tables/files and supported findings. Data, review and purchasing tools support Excel; missing inputs and rows needing review are identified.

My Vietnam-focused work includes Vietnamese workflows, overlapping-revenue and shared-stock checks, additional video safeguards and a rewritten purchasing/replenishment tool with tests.

Five skills focus on Shopee. Orchestration, video and purchasing also serve TikTok Shop and Lazada contexts.

https://github.com/demondbuii/ecom-vn-agent-skills

Built on an open-source foundation; attribution and licenses are in the repository. Operators review before committing actions.
