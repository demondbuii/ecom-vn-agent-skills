# E-commerce VN Agent Skills

**Giao việc vận hành lặp lại cho AI theo từng bước: phí → dữ liệu → giá → nội dung → quảng cáo → mua hàng → báo cáo. Tám skill cho e-commerce Việt Nam, có đầu ra để kiểm tra và ranh giới thao tác rõ ràng.**

**Give AI a clear workflow for recurring operations: fees → data → pricing → content → ads → purchasing → review. Eight skills for Vietnam ecommerce, with reviewable deliverables and explicit action boundaries.**

[Tiếng Việt](#tiếng-việt) · [English](#english) · [Bài giới thiệu / Introduction](INTRODUCTION.vi-en.md)

## Skill độc lập bổ sung / Additional standalone skill

[Shopee Ads Auto for Codex](standalone/ads-shopee-auto-codex/README.md): bộ mới viết độc lập cho báo cáo Ads, Google Sheets và đề xuất ngân sách theo shop, có workbook mẫu và kiểm thử. Nằm ngoài bộ tám skill ở `skills/`.

A separately authored Shopee Ads reporting workflow with a workbook template and tests; installed independently from the original eight-skill collection.

## Tiếng Việt

### Bộ này giải quyết việc gì?

Báo cáo nằm ở nhiều file, phí và doanh thu không cùng cách tính, một kho bán trên nhiều sàn, kế hoạch quảng cáo và lượng hàng cần nhập lại tách rời nhau. **E-commerce VN Agent Skills** chia công việc thành các skill có thể **cài riêng, gọi riêng hoặc nối thành một luồng xử lý** trong Codex.

Mỗi skill có hướng dẫn nghiệp vụ và tiêu chí kiểm tra; các bước cần tính toán lặp lại có công cụ cục bộ đi kèm. Người dùng nhận bảng/tệp và nhận xét có căn cứ, cùng dữ liệu còn thiếu và việc cần quyết định.

**Phạm vi:** năm skill `shopee-vn-*` dành cho Shopee. Điều phối, video, mua hàng/bổ sung tồn được điều chỉnh cho bối cảnh Shopee, TikTok Shop và Lazada tại Việt Nam. Skill không tự kết nối tài khoản người bán; dữ liệu đến từ file hoặc công cụ bạn đã cấp quyền.

### Từ vấn đề hằng ngày đến kết quả nhận được

| Việc thường gặp | Cách bộ skill hỗ trợ | Kết quả để bạn kiểm tra |
|---|---|---|
| Khó biết phí bị trừ có đúng điều khoản của kỳ đó không | Đối chiếu quyết toán với từng khoản phí, cơ sở tính và nguồn | Bảng từng đơn, khoản lệch và điều khoản cần làm rõ |
| File Shop, Ads, Affiliate khác tên cột và cấp dữ liệu | Kiểm tra cách tính chỉ tiêu, ánh xạ cột, khóa trùng và dòng lỗi | Bảng sạch, dòng cần kiểm tra và đối chiếu trước/sau |
| Chạy voucher nhưng chưa rõ giá nào hòa vốn | Lập mô hình theo giá vốn, phí, ưu đãi và chi phí đã có | Kịch bản giá, mức hòa vốn và khoản chi còn thiếu |
| Chưa có kịch bản hoặc kế hoạch quảng cáo rõ ràng | Chuẩn bị ý tưởng/phân cảnh và ngân sách, kỳ theo dõi, điều kiện điều chỉnh | Kịch bản, bảng kế hoạch và tiêu chí đánh giá |
| Tồn đa sàn bị cộng trùng, lượng mua không khớp quy cách | Đối chiếu kho dùng chung, hàng giữ/đang về, đơn vị và lượng đặt tối thiểu | Đề xuất bổ sung, PO dự thảo và chênh lệch cần xử lý |
| Báo cáo có nhiều số nhưng chưa rõ làm gì tiếp | Tách nguồn, so kỳ đủ dữ liệu, nêu bằng chứng và phần chưa rõ | Bảng hiệu quả và hành động ưu tiên cho kỳ tới |

### Các lớp công việc, skill và sản phẩm bàn giao

| Lớp | Skill | Bàn giao chính |
|---|---|---|
| Điều phối | [ecom-vn-ops](skills/ecom-vn-ops/SKILL.md) | Các bước cần chạy, dữ liệu bàn giao, trạng thái và điểm đang chờ |
| Dữ liệu nền | [shopee-vn-fee-check](skills/shopee-vn-fee-check/SKILL.md) | Bảng phí có nguồn, đối soát từng đơn và danh sách sai lệch |
| Dữ liệu nền | [shopee-vn-data-prep](skills/shopee-vn-data-prep/SKILL.md) | Bảng sạch, dòng cần kiểm tra, ánh xạ cột và đối chiếu tổng |
| Quyết định | [shopee-vn-pricing](skills/shopee-vn-pricing/SKILL.md) | Mô hình giá/ưu đãi, hòa vốn và chi phí còn thiếu |
| Nội dung | [ecom-vn-video-creative](skills/ecom-vn-video-creative/SKILL.md) | Ý tưởng, câu mở đầu, phân cảnh, lời đọc, phụ đề dự kiến và prompt; clip từng cảnh khi được giao và công cụ đáp ứng |
| Quảng cáo | [shopee-vn-ads-plan](skills/shopee-vn-ads-plan/SKILL.md) | Kế hoạch SKU/chiến dịch, ngân sách, kỳ đánh giá và điều kiện tăng/giảm/dừng |
| Mua hàng | [ecom-vn-po-build](skills/ecom-vn-po-build/SKILL.md) | Đề xuất tồn, đối chiếu lượng/quy cách/báo giá và PO — đơn mua hàng dự thảo |
| Báo cáo | [shopee-vn-performance-review](skills/shopee-vn-performance-review/SKILL.md) | Chỉ tiêu, so sánh kỳ, vấn đề có bằng chứng và hành động tiếp theo |

### Nối các bước theo công việc

**Phí + dữ liệu → giá/ưu đãi → nội dung → quảng cáo → mua hàng khi cần → báo cáo → điều chỉnh vòng sau.**

- **Hằng ngày:** chuẩn hóa nguồn mới → kiểm tra kết quả → chọn việc ưu tiên.
- **Ra mắt/sale:** kiểm tra tồn và hồ sơ sản phẩm sớm → phí/giá/offer → nội dung và kế hoạch quảng cáo.
- **Đối soát:** đơn/hoàn/quyết toán → phí kỳ vọng/thực tế → khoản lệch → danh sách cần kiểm tra.
- **Bổ sung hàng:** bán + tồn + hàng đang về → nhu cầu → báo giá/quy cách → PO dự thảo.

Đây là luồng tham chiếu, không bắt mọi yêu cầu chạy đủ bảy bước. Kiểm tra phí và chuẩn hóa dữ liệu có thể làm song song khi độc lập; mua hàng là nhánh theo nhu cầu. Ảnh, tiêu đề và mô tả nằm trong [Shopee VN Skills](https://github.com/demondbuii/shopee-vn-skills).

### Phần tôi phát triển cho Việt Nam

Bản Việt Nam do **demondbuii** phát triển và điều chỉnh trên nền tảng mã nguồn mở. Tôi xây dựng quy trình và ví dụ tiếng Việt; bổ sung cách phân biệt sàn/shop, doanh thu Shop/Ads/Affiliate và tồn kho dùng chung; bổ sung bảo vệ cho công cụ video; viết lại công cụ mua hàng/bổ sung tồn theo dữ liệu nội địa, sử dụng Decimal (tính số thập phân để hạn chế sai số tiền tệ) và kèm kiểm thử.

<details>
<summary>Xem đầu vào và câu lệnh mẫu cho từng skill</summary>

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

</details>

### Bắt đầu từ nhu cầu đang có

Chọn skill đúng đầu việc và cung cấp file liên quan, sàn/shop, kỳ dữ liệu, định nghĩa cột/chỉ tiêu, mục tiêu và giới hạn hành động. Nếu chưa rõ nên bắt đầu ở đâu, dùng `$ecom-vn-ops` để lập thứ tự xử lý.

Cần ảnh, tiêu đề và mô tả sản phẩm? Xem [Shopee VN Skills](https://github.com/demondbuii/shopee-vn-skills).

### Bảng và tệp bàn giao

| Phần việc | Công cụ/nguồn tạo tệp | Định dạng có thể dùng |
|---|---|---|
| Làm sạch dữ liệu | `clean_table.py` | CSV, Excel nhiều sheet, báo cáo Markdown/JSON và CSV dòng cần kiểm tra |
| Báo cáo hiệu quả | `roi_review.py` | CSV, Excel nhiều sheet, Markdown/JSON; hỗ trợ so kỳ khi dữ liệu cùng định nghĩa |
| Bổ sung tồn và PO | `procurement.py` | `ket-qua.xlsx`, `chi-tiet.csv`, `ket-qua.json` trong thư mục được chỉ định |
| Tạo clip tùy chọn | `video_render.py` | Nhật ký CSV/XLSX/JSON; clip từng cảnh khi tạo thật thành công |
| Phí, giá, kế hoạch quảng cáo và điều phối | Hướng dẫn skill + công cụ bảng tính/tài liệu có trong phiên | Bảng hoặc tài liệu theo yêu cầu; không có script tính riêng cho mọi bước |

Công cụ dữ liệu/báo cáo đọc CSV/XLSX; chọn sheet, dòng tiêu đề và ánh xạ cột theo file thực tế. Công cụ mua hàng nhận JSON chuẩn hóa sau khi đối chiếu Excel/CSV/chứng từ; người vận hành không cần tự viết JSON. File tính toán không thay cho quyết định duyệt, và clip từng cảnh chưa đồng nghĩa video đã dựng hoàn chỉnh.

### Thử công cụ với ví dụ có sẵn

Chạy từ thư mục gốc của kho, dùng Python sẵn có. Hai lệnh mua hàng dùng dữ liệu giả lập; lệnh video chỉ xem yêu cầu dự kiến, không gọi API hoặc tạo video thật.

```text
python -X utf8 skills/ecom-vn-po-build/scripts/procurement.py replenish skills/ecom-vn-po-build/assets/replenish-demo.json --out-dir outputs/replenish-demo
python -X utf8 skills/ecom-vn-po-build/scripts/procurement.py po skills/ecom-vn-po-build/assets/po-demo.json --out-dir outputs/po-demo
python -X utf8 skills/ecom-vn-video-creative/scripts/video_render.py skills/ecom-vn-video-creative/assets/storyboard-demo.csv --provider mock --print-request --out outputs/video-preview.csv
```

Đọc [hướng dẫn công cụ mua hàng](skills/ecom-vn-po-build/references/helper.md) trước khi thay dữ liệu thật. Bảng dòng lỗi/cảnh báo hoặc trạng thái cần bổ sung là một phần kết quả; không coi có tệp là đã đủ điều kiện mua. Công cụ mua hàng từ chối ghi đè mặc định; dùng thư mục mới cho lần thử tiếp theo.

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

### What does this collection solve?

Reports live in different files, fees and revenue use different definitions, several marketplaces share one stock pool, and ad plans are disconnected from reorder decisions. **E-commerce VN Agent Skills** separates that work into skills you can **install independently, invoke individually or connect into a Codex workflow**.

Each skill includes business guidance and review criteria. Repeatable calculation steps also have local tools. Deliverables combine reviewable tables/files with evidence, missing inputs and decisions still required.

**Scope:** the five `shopee-vn-*` skills focus on Shopee. Orchestration, video and purchasing/replenishment are adapted for Shopee, TikTok Shop and Lazada in Vietnam. Skills do not automatically connect to seller accounts; inputs come from files or tools you have authorized.

### From daily problems to reviewable results

| Common problem | How the skills help | What you can review |
|---|---|---|
| It is unclear whether deductions match the period’s terms | Reconcile settlements against each fee, calculation basis and source | Per-order checks, differences and terms needing clarification |
| Shop, Ads and Affiliate exports use different fields and levels of detail | Check definitions, map columns and validate duplicate keys and invalid rows | Clean tables, review rows and before/after reconciliation |
| A voucher launches before break-even is understood | Model verified product costs, fees, offers and available expenses | Price scenarios, break-even and missing costs |
| Creative and advertising plans are vague | Develop concepts/storyboards plus budgets, observation periods and review conditions | Scripts, planning tables and evaluation criteria |
| Shared stock is counted twice or order quantities ignore pack sizes | Reconcile shared pools, held/incoming stock, units and minimum order quantities | Replenishment proposals, draft POs and unresolved differences |
| Reports contain numbers but no clear next step | Separate sources, compare complete periods and state evidence and uncertainty | Performance tables and priorities for the next period |

### Workflow layers, skills and deliverables

| Layer | Skill | Main deliverables |
|---|---|---|
| Orchestration | [ecom-vn-ops](skills/ecom-vn-ops/SKILL.md) | Required steps, hand-off inputs, status and blockers |
| Data foundation | [shopee-vn-fee-check](skills/shopee-vn-fee-check/SKILL.md) | Sourced fee tables, per-order reconciliation and differences |
| Data foundation | [shopee-vn-data-prep](skills/shopee-vn-data-prep/SKILL.md) | Clean tables, review rows, field mappings and total checks |
| Decisions | [shopee-vn-pricing](skills/shopee-vn-pricing/SKILL.md) | Price/offer models, break-even and missing costs |
| Content | [ecom-vn-video-creative](skills/ecom-vn-video-creative/SKILL.md) | Concepts, hooks, storyboards, voiceover, planned captions and prompts; individual clips when authorized and supported by the tools |
| Advertising | [shopee-vn-ads-plan](skills/shopee-vn-ads-plan/SKILL.md) | SKU/campaign plans, budgets, review periods and increase/decrease/stop conditions |
| Purchasing | [ecom-vn-po-build](skills/ecom-vn-po-build/SKILL.md) | Stock proposals, quantity/unit/quote checks and draft purchase orders |
| Review | [shopee-vn-performance-review](skills/shopee-vn-performance-review/SKILL.md) | Metrics, period comparisons, supported findings and next actions |

### Connect steps around the job

**Fees + data → pricing/offers → content → ads → purchasing when needed → review → adjust the next cycle.**

- **Daily operations:** normalize new inputs → review results → set priorities.
- **Launches/sales:** check stock and product facts early → fees/pricing/offers → content and ad planning.
- **Reconciliation:** orders/refunds/settlements → expected/actual fees → differences → review list.
- **Replenishment:** sales + inventory + incoming stock → demand → quotes/pack sizes → draft PO.

This is a reference flow, not a requirement to run every stage. Independent fee checks and data preparation can run in parallel. Purchasing is an optional branch. Product images, titles and descriptions are in [Shopee VN Skills](https://github.com/demondbuii/shopee-vn-skills).

### What I developed for Vietnam

**demondbuii** developed and adapted this Vietnam edition on an open-source foundation. My contributions include Vietnamese workflows and examples; separation of marketplaces/stores, Shop/Ads/Affiliate revenue and shared inventory; additional safeguards for the video tool; and a rewritten purchasing/replenishment tool using local data structures and Decimal calculations, with tests.

<details>
<summary>Inputs and sample prompts for each skill</summary>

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

</details>

### Start with the job in front of you

Choose the relevant skill and provide the files, marketplace/store, period, column/metric definitions, goal and action boundaries. If you are unsure where to start, ask `$ecom-vn-ops` to sequence the work.

For product images, titles and descriptions, see [Shopee VN Skills](https://github.com/demondbuii/shopee-vn-skills).

### Tables and files you receive

| Work | File-producing tool/source | Available formats |
|---|---|---|
| Data cleaning | `clean_table.py` | CSV, multi-sheet Excel, Markdown/JSON reports and review-row CSV |
| Performance review | `roi_review.py` | CSV, multi-sheet Excel, Markdown/JSON; period comparison when definitions match |
| Replenishment and POs | `procurement.py` | `ket-qua.xlsx`, `chi-tiet.csv`, `ket-qua.json` in the specified directory |
| Optional clip generation | `video_render.py` | CSV/XLSX/JSON ledger; individual clips after successful live generation |
| Fees, pricing, ad planning and orchestration | Skill guidance plus spreadsheet/document tools available in the session | Requested tables/documents; not every stage has a dedicated calculation script |

Data/report tools read CSV/XLSX; select sheets, header rows and field mappings for the actual file. The purchasing tool accepts normalized JSON after checking source spreadsheets/documents; operators do not have to write JSON themselves. Calculation files do not constitute approval, and individual clips are not a fully edited video.

### Try the bundled examples

Run from the repository root with an existing Python installation. Purchasing commands use synthetic data. The video command previews the planned request only; it makes no API call and does not generate a real video.

```text
python -X utf8 skills/ecom-vn-po-build/scripts/procurement.py replenish skills/ecom-vn-po-build/assets/replenish-demo.json --out-dir outputs/replenish-demo
python -X utf8 skills/ecom-vn-po-build/scripts/procurement.py po skills/ecom-vn-po-build/assets/po-demo.json --out-dir outputs/po-demo
python -X utf8 skills/ecom-vn-video-creative/scripts/video_render.py skills/ecom-vn-video-creative/assets/storyboard-demo.csv --provider mock --print-request --out outputs/video-preview.csv
```

Read the [purchasing tool guide](skills/ecom-vn-po-build/references/helper.md) before using real data. Invalid rows, warnings and incomplete statuses are part of the result; the presence of an output file does not mean a purchase is ready for approval. The purchasing tool refuses overwrites by default; use a new output directory for another trial.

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
