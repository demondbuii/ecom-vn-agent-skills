# E-commerce VN Agent Skills

**Từ dữ liệu rời rạc đến kế hoạch vận hành có thể kiểm tra và triển khai.**

**Turn scattered ecommerce data into operational plans you can review and act on.**

[Tiếng Việt](#tiếng-việt) · [English](#english)

## Tiếng Việt

### Tám skill cho công việc e-commerce Việt Nam

Mỗi ngày vận hành shop là nhiều đầu việc nối tiếp nhau: gộp báo cáo, kiểm tra phí, tính giá, lập kế hoạch quảng cáo, làm video và tính hàng cần nhập. **E-commerce VN Agent Skills** giúp bạn giao từng phần cho Codex với dữ liệu đầu vào và kết quả cụ thể.

Skill là bộ hướng dẫn để AI biết cần hỏi gì, xử lý thế nào và trả kết quả ra sao. Bạn có thể cài từng skill, dùng riêng hoặc nối chúng theo nhu cầu.

**Phạm vi sàn:** năm skill có tiền tố `shopee-vn` phục vụ Shopee. Điều phối, video và mua hàng được điều chỉnh cho bối cảnh Shopee, TikTok Shop và Lazada. Đây không phải kết nối tự động tới tài khoản người bán.

### Phần tôi phát triển cho Việt Nam

Bản Việt Nam do **demondbuii** phát triển và điều chỉnh trên nền tảng mã nguồn mở. Tôi xây dựng quy trình và ví dụ tiếng Việt; bổ sung cách phân biệt sàn/shop, doanh thu Shop/Ads/Affiliate và tồn kho dùng chung; bổ sung bảo vệ cho công cụ video; viết lại công cụ mua hàng/bổ sung tồn theo dữ liệu nội địa, sử dụng tính toán Decimal và kèm kiểm thử.

### 1. Điều phối — biến một yêu cầu lớn thành các bước rõ ràng

[ecom-vn-ops](skills/ecom-vn-ops/SKILL.md)

**Bạn cung cấp:** Mục tiêu công việc, sàn/shop, thời gian, dữ liệu sẵn có và giới hạn hành động.

**Bạn nhận:** Chọn những skill cần dùng, sắp xếp bước xử lý, chỉ rõ dữ liệu còn thiếu và nối kết quả giữa các bước. Phù hợp khi một việc cần vừa đọc báo cáo, vừa tính giá hoặc chuẩn bị nội dung.

```text
Dùng $ecom-vn-ops đọc các báo cáo này, giữ riêng từng sàn/shop và đề xuất ba việc ưu tiên hôm nay.
```

### 2. Dữ liệu — chuẩn bị bảng đủ sạch để phân tích

[shopee-vn-data-prep](skills/shopee-vn-data-prep/SKILL.md)

**Bạn cung cấp:** Các file xuất từ hệ thống, định nghĩa cột, mã SKU và kỳ báo cáo.

**Bạn nhận:** Chuẩn hóa, gộp dữ liệu theo yêu cầu, phát hiện dòng trùng và dòng lỗi để bạn đối chiếu trước khi tính toán. Ô thiếu không tự chuyển thành 0.

```text
Dùng $shopee-vn-data-prep chuẩn hóa các file này; ghi rõ dòng trùng, dòng lỗi và dữ liệu còn thiếu.
```

### 3. Đối soát phí — hiểu các khoản khấu trừ và tiền thực nhận

[shopee-vn-fee-check](skills/shopee-vn-fee-check/SKILL.md)

**Bạn cung cấp:** Đơn đã quyết toán, bảng khấu trừ và điều khoản phí áp dụng đúng kỳ.

**Bạn nhận:** Đối chiếu phí, khoản khấu trừ và số tiền thực nhận; chỉ ra chênh lệch cần kiểm tra. Không tự dùng mức phí trong ví dụ làm chính sách hiện hành.

```text
Dùng $shopee-vn-fee-check đối soát các đơn này theo điều khoản đính kèm; tách khoản có căn cứ và khoản cần kiểm tra.
```

### 4. Giá bán — nhìn phần còn lại trước khi chạy ưu đãi

[shopee-vn-pricing](skills/shopee-vn-pricing/SKILL.md)

**Bạn cung cấp:** Giá vốn, giá bán, phí có nguồn, voucher, đóng gói và các chi phí liên quan.

**Bạn nhận:** So sánh phương án giữ giá, đổi giá hoặc thêm voucher; tính hòa vốn và biên còn lại theo dữ liệu được cung cấp. Chi phí chưa đủ sẽ được đánh dấu, chưa gọi là lợi nhuận ròng.

```text
Dùng $shopee-vn-pricing so sánh ba phương án giá cho SKU này và chỉ rõ chi phí chưa có dữ liệu.
```

### 5. Quảng cáo — có kế hoạch ngân sách và điều kiện đánh giá

[shopee-vn-ads-plan](skills/shopee-vn-ads-plan/SKILL.md)

**Bạn cung cấp:** Mục tiêu, ngân sách, nhóm sản phẩm, hiệu quả trước đó và giới hạn biên lợi nhuận nếu có.

**Bạn nhận:** Đề xuất phân bổ ngân sách, hướng thử nghiệm và các chỉ tiêu để theo dõi, cùng điều kiện cần xem xét điều chỉnh. Kế hoạch để người vận hành duyệt và thực hiện.

```text
Dùng $shopee-vn-ads-plan lập kế hoạch cho ngân sách này, nêu giả định và điều kiện đánh giá từng nhóm sản phẩm.
```

### 6. Báo cáo hiệu quả — từ số liệu đến việc cần làm

[shopee-vn-performance-review](skills/shopee-vn-performance-review/SKILL.md)

**Bạn cung cấp:** Báo cáo Shop, Ads và Affiliate, ngày chốt dữ liệu, mục tiêu và chi phí sẵn có.

**Bạn nhận:** Đọc kết quả, tìm chỗ cần chú ý và đề xuất hành động tiếp theo. Giữ riêng các nguồn doanh thu có thể trùng nhau, giải thích định nghĩa chỉ tiêu và giới hạn dữ liệu.

```text
Dùng $shopee-vn-performance-review phân tích kỳ này; tách Shop, Ads, Affiliate và đề xuất ba hành động có căn cứ.
```

### 7. Video — từ thông số sản phẩm đến kịch bản có thể triển khai

[ecom-vn-video-creative](skills/ecom-vn-video-creative/SKILL.md)

**Bạn cung cấp:** Ảnh/thông số sản phẩm, khách hàng mục tiêu, vị trí đăng, thông điệp và thời lượng mong muốn.

**Bạn nhận:** Ý tưởng, câu mở đầu, kịch bản, phân cảnh, phụ đề và câu lệnh tạo video phù hợp từng vị trí đăng. Kết nối tạo clip là lựa chọn riêng, chỉ dùng khi được giao và có phạm vi chi phí phù hợp.

```text
Dùng $ecom-vn-video-creative viết ba hướng video cho sản phẩm này, có phân cảnh và phụ đề. Chỉ giao kịch bản, chưa tạo clip.
```

### 8. Mua hàng và bổ sung tồn — đặt đúng nhu cầu, kiểm tra trước khi chốt

[ecom-vn-po-build](skills/ecom-vn-po-build/SKILL.md)

**Bạn cung cấp:** Bán hàng, tồn kho, hàng đang về, thời gian nhập, quy cách/MOQ, báo giá, thuế và ngân sách.

**Bạn nhận:** Đề xuất lượng bổ sung, đối chiếu báo giá và lập PO — đơn mua hàng dự thảo. Kiểm tra kho dùng chung giữa các sàn, quy cách đặt hàng và chênh lệch so với nhu cầu; chưa tự gửi đơn.

```text
Dùng $ecom-vn-po-build đề xuất lượng bổ sung từ các file này, kiểm tra kho dùng chung và lập PO dự thảo. Chưa gửi nhà cung cấp.
```

### Bắt đầu từ nhu cầu đang có

Chọn skill đúng đầu việc và cung cấp file liên quan, sàn/shop, kỳ dữ liệu, định nghĩa cột/chỉ tiêu, mục tiêu và giới hạn hành động. Nếu chưa rõ nên bắt đầu ở đâu, dùng `$ecom-vn-ops` để lập thứ tự xử lý.

Cần ảnh, tiêu đề và mô tả sản phẩm? Xem [Shopee VN Skills](https://github.com/demondbuii/shopee-vn-skills).

### Cài trong Codex

```text
git clone https://github.com/demondbuii/ecom-vn-agent-skills.git
```

Chép các thư mục skill cần dùng từ `skills/` vào:

- Windows: `$env:USERPROFILE\.codex\skills`
- macOS/Linux: `~/.codex/skills`

Sao lưu và đối chiếu trước khi thay skill trùng tên. Mở chat mới nếu Codex chưa cập nhật danh sách. Các công cụ tính toán cần Python 3.8+; dùng `-X utf8` trên Windows. Không cần gói Python ngoài cho các helper trong kho.

### Nguyên tắc dữ liệu và hành động

- Doanh thu Shop, Ads và Affiliate có thể trùng nhau; không cộng thành một tổng.
- Ghi ngày chốt, định nghĩa chỉ tiêu và tiền tệ của từng nguồn; ô thiếu không tự thành 0.
- Phí/thuế cần nguồn và cơ sở tính. Thiếu giá vốn hoặc chi phí vận hành thì chưa kết luận lợi nhuận ròng.
- Tồn hiển thị trên nhiều sàn có thể cùng trỏ một kho; không cộng kho dùng chung nhiều lần.
- Người vận hành kiểm tra trước khi đăng bán, đổi giá, điều chỉnh ngân sách hoặc chốt mua hàng. Một yêu cầu phân tích không tự cấp quyền gửi PO, chuyển tiền, thay tồn hoặc chạy tác vụ nền.

### Video và bảo mật

Ý tưởng, kịch bản và câu lệnh tạo video không cần API key. Công cụ video mặc định chạy thử không mạng; có bảo vệ nơi nhận khóa, chặn chuyển hướng/địa chỉ nội bộ, ràng buộc ảnh/đường dẫn và tránh tự gửi lại yêu cầu tạo clip sau lỗi mạng. Cấu hình dịch vụ/model kế thừa chưa chứng minh API hiện vẫn tương thích; chưa thử bằng tài khoản/API trả phí thật.

Công cụ dữ liệu, báo cáo và mua hàng xử lý cục bộ. Xem chi tiết tại [SECURITY](SECURITY.md).

### Kiểm thử

Chạy từ thư mục kho:

```text
python -X utf8 -m unittest discover -s tests -v
```

Kiểm thử dùng dữ liệu và mạng giả lập, bao gồm số học, ranh giới tệp/API, chạy thử, phụ đề, tiếp tục tạo clip và mẫu PO. Ca symbolic link có thể bỏ qua nếu Windows thiếu quyền. Đây không phải kiểm định mọi API hoặc bảo đảm bảo mật tuyệt đối.

### Ghi nhận, giấy phép và phạm vi

Xem [NOTICE](NOTICE.md), [LICENSE](LICENSE) và LICENSE trong từng skill. Giữ nguyên thông báo bản quyền và giấy phép MIT của phần kế thừa. Phần phát triển, kiểm thử và tài liệu bổ sung của bản Việt Nam cũng được phân phối theo MIT.

Kho đóng gói tám skill đã chọn, không gồm mô-đun sổ chứng từ viết tay; không chứa báo cáo nội bộ, đơn hàng, thông tin nhà cung cấp thực tế hoặc thông tin đăng nhập. Dự án cộng đồng độc lập, không phải sản phẩm chính thức của các sàn hoặc OpenAI. Phát triển và duy trì: [demondbuii](https://github.com/demondbuii).

---

## English

### Eight skills for ecommerce work in Vietnam

Daily store operations connect many jobs: combining reports, checking fees, pricing products, planning ads, creating video briefs and calculating what to reorder. **E-commerce VN Agent Skills** helps you brief Codex for each job with clear inputs and practical outputs.

A skill is a set of instructions that guides AI on what to ask, how to work and what to deliver. Install skills individually and use them separately or together.

**Marketplace scope:** the five `shopee-vn` skills focus on Shopee. Orchestration, video and purchasing are adapted for Shopee, TikTok Shop and Lazada contexts. This is not an automatic connection to seller accounts.

### What I developed for Vietnam

**demondbuii** developed and adapted this Vietnam edition on an open-source foundation. My contributions include Vietnamese workflows and examples; separation of marketplaces/stores, Shop/Ads/Affiliate revenue and shared inventory; additional safeguards for the video tool; and a rewritten purchasing/replenishment tool using local data structures and Decimal calculations, with tests.

### 1. Orchestration — turn a broad request into clear steps

[ecom-vn-ops](skills/ecom-vn-ops/SKILL.md)

**Provide:** Your goal, marketplace/store, period, available data and action boundaries.

**Receive:** Select the skills needed, sequence the work, identify missing inputs and connect outputs across steps. Useful when one request combines reporting, pricing or content work.

```text
Use $ecom-vn-ops to review these reports, keep marketplaces/stores separate and suggest three priorities for today.
```

### 2. Data preparation — get messy exports ready for analysis

[shopee-vn-data-prep](skills/shopee-vn-data-prep/SKILL.md)

**Provide:** System exports, column definitions, SKU identifiers and reporting periods.

**Receive:** Normalize and combine the requested data, identify duplicate and invalid rows and prepare them for review before calculations. Missing values do not automatically become zero.

```text
Use $shopee-vn-data-prep to normalize these files and report duplicate rows, invalid rows and missing data.
```

### 3. Fee reconciliation — understand deductions and net receipts

[shopee-vn-fee-check](skills/shopee-vn-fee-check/SKILL.md)

**Provide:** Settled orders, deduction statements and fee terms applicable to the same period.

**Receive:** Reconcile fees, deductions and net receipts, and flag differences requiring investigation. Example fee rates are not treated as current platform policy.

```text
Use $shopee-vn-fee-check to reconcile these orders against the attached terms; separate supported items from items needing review.
```

### 4. Pricing — see what remains before launching an offer

[shopee-vn-pricing](skills/shopee-vn-pricing/SKILL.md)

**Provide:** Cost of goods, selling prices, sourced fees, vouchers, packaging and other relevant costs.

**Receive:** Compare keeping a price, changing it or adding a voucher; calculate break-even and remaining margin from the supplied costs. Missing costs are flagged, and incomplete results are not called net profit.

```text
Use $shopee-vn-pricing to compare three price scenarios for this SKU and identify any missing cost inputs.
```

### 5. Ad planning — set budgets and review criteria

[shopee-vn-ads-plan](skills/shopee-vn-ads-plan/SKILL.md)

**Provide:** Objectives, budget, product groups, past performance and margin constraints where available.

**Receive:** Propose budget allocation, test directions, metrics to track and conditions for reviewing changes. The operator reviews and implements the plan.

```text
Use $shopee-vn-ads-plan to build a plan for this budget, with assumptions and review criteria for each product group.
```

### 6. Performance review — turn reports into next actions

[shopee-vn-performance-review](skills/shopee-vn-performance-review/SKILL.md)

**Provide:** Shop, Ads and Affiliate reports, data cutoffs, targets and available costs.

**Receive:** Review results, highlight areas needing attention and recommend next actions. Keep potentially overlapping revenue sources separate and explain metric definitions and data limits.

```text
Use $shopee-vn-performance-review to analyze this period; separate Shop, Ads and Affiliate and recommend three evidence-based actions.
```

### 7. Video creative — turn product facts into an actionable script

[ecom-vn-video-creative](skills/ecom-vn-video-creative/SKILL.md)

**Provide:** Product photos/specifications, target audience, placement, message and preferred duration.

**Receive:** Concepts, opening hooks, scripts, storyboards, captions and generation prompts suited to the placement. Actual video generation is optional and requires an explicit brief and an appropriate spending scope.

```text
Use $ecom-vn-video-creative to develop three video concepts with storyboards and captions. Deliver scripts only; do not generate clips yet.
```

### 8. Purchasing and replenishment — plan quantities before committing

[ecom-vn-po-build](skills/ecom-vn-po-build/SKILL.md)

**Provide:** Sales, inventory, incoming stock, lead time, pack sizes/MOQs, quotes, taxes and budget.

**Receive:** Propose replenishment quantities, compare quotes and prepare a draft purchase order (PO). Check inventory shared across marketplaces, ordering constraints and differences from demand; orders are not sent automatically.

```text
Use $ecom-vn-po-build to propose replenishment, check shared inventory and prepare a draft PO. Do not send it to suppliers.
```

### Start with the job in front of you

Choose the relevant skill and provide the files, marketplace/store, period, column/metric definitions, goal and action boundaries. If you are unsure where to start, ask `$ecom-vn-ops` to sequence the work.

For product images, titles and descriptions, see [Shopee VN Skills](https://github.com/demondbuii/shopee-vn-skills).

### Install in Codex

```text
git clone https://github.com/demondbuii/ecom-vn-agent-skills.git
```

Copy the skill folders you need from `skills/` into:

- Windows: `$env:USERPROFILE\.codex\skills`
- macOS/Linux: `~/.codex/skills`

Back up and compare existing skills before replacing same-name folders. Start a new chat if the list has not refreshed. Calculation tools require Python 3.8+; use `-X utf8` on Windows. No external Python packages are required by the repository helpers.

### Data and action principles

- Shop, Ads and Affiliate revenue may overlap; do not add them together as total revenue.
- Keep source cutoffs, metric definitions and currencies explicit; missing values do not automatically become zero.
- Fees/taxes need sources and calculation bases. Without cost of goods or operating costs, do not conclude net profit.
- Listings across marketplaces may share one physical stock pool; do not count the same inventory more than once.
- Operators review before publishing, changing prices, adjusting budgets or committing purchases. An analysis request does not authorize sending POs, transferring money, changing stock or starting background jobs.

### Video and security

Concepts, scripts and generation prompts require no API key. The video tool defaults to a network-free dry run and adds destination checks for credentials, redirect/internal-address blocking, image/path restrictions and safeguards against automatically resubmitting generation requests after network errors. Inherited provider/model settings do not prove current API compatibility; no live paid account/API test has been performed.

Data, reporting and purchasing tools process files locally. See [SECURITY](SECURITY.md).

### Tests

Run from the repository directory:

```text
python -X utf8 -m unittest discover -s tests -v
```

Tests use synthetic data and mocked networking to cover arithmetic, file/API boundaries, dry runs, captions, generation resume and draft POs. The symbolic-link test may be skipped if Windows lacks permission. This is not certification of every API or an absolute security guarantee.

### Attribution, license and scope

See [NOTICE](NOTICE.md), [LICENSE](LICENSE) and each skill’s LICENSE file. Inherited copyright notices and MIT terms are preserved. Vietnam-edition development, tests and additional documentation are also distributed under MIT.

This repository packages eight selected skills, excluding the handwritten-receipt ledger module and internal reports, real order/supplier data or credentials. It is an independent community project, not an official marketplace or OpenAI product. Developed and maintained by [demondbuii](https://github.com/demondbuii).
