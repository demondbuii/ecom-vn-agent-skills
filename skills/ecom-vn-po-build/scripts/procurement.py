"""Local replenishment and draft-PO calculations; normalized JSON input, no network."""
import argparse
import csv
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation, ROUND_CEILING, ROUND_HALF_UP
import io
import json
import os
import re
from pathlib import Path
import tempfile

import sheetio


class InputError(ValueError):
    pass


def num(value, name, minimum=None):
    if value is None or isinstance(value, bool) or str(value).strip() == "":
        raise InputError(f"Thiếu {name}")
    try:
        number = Decimal(str(value))
    except InvalidOperation as exc:
        raise InputError(f"{name} không phải số chuẩn; cần chuẩn hóa dấu phân cách") from exc
    if not number.is_finite() or (minimum is not None and number < minimum):
        raise InputError(f"{name} không hợp lệ")
    if number and (number.adjusted() > 18 or number.adjusted() < -12):
        raise InputError(f"{name} vượt phạm vi số hỗ trợ")
    return number


def whole(value, name, minimum=0):
    number = num(value, name, minimum)
    if number != number.to_integral_value():
        raise InputError(f"{name} phải là số nguyên theo đơn vị gốc")
    return number


def text(value, name):
    if not isinstance(value, str) or not value.strip():
        raise InputError(f"Thiếu {name}")
    return value.strip()


def day(value, name):
    try:
        value = text(value, name)
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            raise InputError(f"{name} phải có dạng YYYY-MM-DD")
        return date.fromisoformat(value)
    except ValueError as exc:
        raise InputError(f"{name} phải có dạng YYYY-MM-DD") from exc


def issue(code, detail, severity="warning", row=None):
    return {"code": code, "detail": detail, "severity": severity, "row": row}


def ceil_multiple(value, multiple):
    return (value / multiple).to_integral_value(rounding=ROUND_CEILING) * multiple


def replenish(data):
    as_of = day(data.get("as_of"), "as_of")
    source = data.get("pools")
    if not isinstance(source, list) or not source:
        raise InputError("pools phải là danh sách, một hàng cho một pool_id + SKU")
    rows, issues, seen = [], [], set()
    duplicated = set()
    if any(not isinstance(record, dict) for record in source):
        raise InputError("Mỗi pool phải là một đối tượng")
    for record in source:
        key = (record.get("pool_id"), record.get("sku"))
        if key in seen:
            duplicated.add(key)
        seen.add(key)
    for index, record in enumerate(source, 1):
        try:
            pool = text(record.get("pool_id"), "pool_id")
            sku = text(record.get("sku"), "sku")
            unit = text(record.get("base_unit"), "base_unit")
            if (pool, sku) in duplicated:
                raise InputError("Trùng pool_id + SKU: xác minh snapshot kho dùng chung, không cộng hai lần")
            basis = record.get("stock_basis")
            if basis == "available_net":
                available = whole(record.get("available_qty"), "available_qty", minimum=None)
            elif basis == "physical_gross":
                if record.get("deductions_disjoint") is not True:
                    raise InputError("Chưa xác nhận các khoản trừ tồn không chồng lặp")
                physical = whole(record.get("physical_qty"), "physical_qty")
                deductions = sum((whole(record.get(field), field) for field in
                                  ("reserved_qty", "damaged_qty", "sample_qty", "other_hold_qty")), Decimal(0))
                available = physical - deductions
            else:
                raise InputError("stock_basis cần physical_gross hoặc available_net")
            sold = whole(record.get("sold_qty"), "sold_qty")
            observed = whole(record.get("observed_days"), "observed_days", 1)
            lead = int(whole(record.get("lead_days"), "lead_days"))
            review = int(whole(record.get("review_days"), "review_days"))
            safety = whole(record.get("safety_qty"), "safety_qty")
            multiple = whole(record.get("order_multiple_base"), "order_multiple_base", 1)
            moq = whole(record.get("moq_base"), "moq_base")
            if record.get("calendar") != "calendar_days":
                raise InputError("Helper cần ngày lịch; ngày làm việc phải quy đổi theo lịch đã xác nhận")
            if "incoming" not in record or not isinstance(record["incoming"], list):
                raise InputError("Cần incoming; danh sách rỗng có nghĩa đã xác nhận không có hàng đang về")
            if lead + review > 3660:
                raise InputError("Kỳ tính vượt giới hạn helper 3660 ngày; dùng mô hình riêng")
            horizon = as_of + timedelta(days=lead + review)
            daily = sold / observed
            incoming, receipts = Decimal(0), {}
            ids = set()
            for shipment in record["incoming"]:
                if not isinstance(shipment, dict):
                    raise InputError("Mỗi incoming phải là một đối tượng")
                incoming_id = text(shipment.get("incoming_id"), "incoming_id")
                if incoming_id in ids:
                    raise InputError("Trùng incoming_id; cần xác minh dòng PO/lịch giao, không cộng lại")
                ids.add(incoming_id)
                qty = whole(shipment.get("open_qty"), "open_qty")
                if qty == 0 or shipment.get("status") in ("cancelled", "received"):
                    continue
                if shipment.get("status") != "confirmed":
                    issues.append(issue("incoming_unconfirmed", f"{pool}/{sku}/{incoming_id}: chưa tính hàng chưa xác nhận", row=index))
                    continue
                eta = day(shipment.get("eta"), "eta")
                if eta <= as_of:
                    issues.append(issue("incoming_overdue", f"{pool}/{sku}/{incoming_id}: quá ngày chốt nhưng chưa nhập kho; cần xác minh", row=index))
                    continue
                if eta <= horizon:
                    incoming += qty
                    receipts[eta] = receipts.get(eta, Decimal(0)) + qty
                else:
                    issues.append(issue("incoming_after_horizon", f"{pool}/{sku}/{incoming_id}: về ngoài kỳ bảo phủ", row=index))
            target = (sold * (lead + review) / observed + safety).to_integral_value(rounding=ROUND_CEILING)
            shortage = max(Decimal(0), target - available - incoming)
            suggested = ceil_multiple(max(shortage, moq), multiple) if shortage else Decimal(0)
            stock = available
            risk_date = as_of if stock < 0 else None
            # Snapshot is end-of-day. Receipts are assumed usable at start of their ETA day.
            cumulative_receipts = Decimal(0)
            for offset in range(1, lead):
                current = as_of + timedelta(days=offset)
                cumulative_receipts += receipts.get(current, Decimal(0))
                stock = available + cumulative_receipts - sold * offset / observed
                if stock < 0 and risk_date is None:
                    risk_date = current
            if risk_date:
                issues.append(issue("stockout_before_replenishment",
                                    f"{pool}/{sku}: nguy cơ thiếu trước đợt mua mới, từ {risk_date}", row=index))
            if record.get("sales_window_representative") is not True:
                issues.append(issue("demand_scenario_only",
                                    f"{pool}/{sku}: chưa xác nhận kỳ bán đại diện; số mua chỉ là kịch bản", row=index))
            rows.append({"pool_id": pool, "sku": sku, "base_unit": unit, "available_qty": available,
                         "daily_demand": daily, "lead_days": lead, "review_days": review,
                         "safety_qty": safety, "eligible_incoming_qty": incoming,
                         "target_qty": target, "shortage_qty": shortage,
                         "suggested_purchase_base": suggested, "moq_base": moq,
                         "order_multiple_base": multiple, "coverage_end": horizon.isoformat(),
                         "stockout_risk_date": risk_date.isoformat() if risk_date else None})
        except (InputError, TypeError) as exc:
            issues.append(issue("invalid_pool", str(exc), "error", index))
    return {"mode": "replenish", "status": "partial" if issues else "draft_ready_for_review",
            "as_of": as_of.isoformat(), "rows": rows, "issues": issues,
            "assumptions": ["Tồn chốt cuối ngày as_of; incoming đến được dùng đầu ngày ETA.",
                            "Nhu cầu/ngày = sold_qty / observed_days; không tự hiệu chỉnh sale/hết hàng.",
                            "Đơn vị gốc đã chuẩn hóa trước khi chạy; không tự cộng tồn hiển thị nhiều sàn."]}


def money(value, precision):
    try:
        return value.quantize(Decimal(1).scaleb(-precision), rounding=ROUND_HALF_UP)
    except InvalidOperation as exc:
        raise InputError("Số tiền vượt phạm vi tính toán") from exc


def build_po(data):
    issues, lines, seen = [], [], set()
    required = ("po_no", "supplier", "warehouse_id", "currency", "payment_terms", "delivery_terms")
    header = {}
    for key in required:
        try:
            header[key] = text(data.get(key), key)
        except InputError as exc:
            issues.append(issue("missing_header", str(exc), "error"))
            header[key] = None
    currency = (header["currency"] or "").upper()
    if currency:
        if not re.fullmatch(r"[A-Z]{3}", currency):
            raise InputError("currency cần mã ba ký tự đã xác nhận")
        header["currency"] = currency
    order_date = day(data.get("order_date"), "order_date")
    precision = int(whole(data.get("currency_decimals"), "currency_decimals"))
    if precision > 4:
        raise InputError("currency_decimals chỉ hỗ trợ 0..4")
    if data.get("rounding") != "half_up_per_line":
        raise InputError("Cần xác nhận rounding=half_up_per_line; cách làm tròn khác dùng mô hình riêng")
    requested = day(data["requested_arrival"], "requested_arrival") if data.get("requested_arrival") else None
    if not isinstance(data.get("lines"), list) or not data["lines"]:
        raise InputError("PO cần lines không rỗng")
    totals = {"net": Decimal(0), "vat": Decimal(0), "gross": Decimal(0)}
    for index, row in enumerate(data["lines"], 1):
        try:
            if not isinstance(row, dict):
                raise InputError("Mỗi dòng PO phải là một đối tượng")
            line_id = text(row.get("line_id"), "line_id")
            if line_id in seen:
                raise InputError("Trùng line_id; không âm thầm cộng hoặc bỏ dòng")
            seen.add(line_id)
            sku = text(row.get("sku"), "sku")
            if row.get("supplier") and str(row["supplier"]).strip() != header["supplier"]:
                raise InputError("Nhà cung cấp dòng không khớp PO")
            if row.get("warehouse_id") and str(row["warehouse_id"]).strip() != header["warehouse_id"]:
                raise InputError("Kho nhận của dòng không khớp PO")
            name = text(row.get("product_name"), "product_name")
            unit = text(row.get("purchase_unit"), "purchase_unit")
            base_unit = text(row.get("base_unit"), "base_unit")
            if row.get("price_unit") != unit:
                raise InputError("Đơn vị báo giá khác đơn vị đặt mua")
            if str(row.get("currency", "")).upper() != currency or not currency:
                raise InputError("Tiền tệ dòng không khớp PO; tách PO hoặc quy đổi có căn cứ")
            qty = num(row.get("qty"), "qty", Decimal("0.0000001"))
            step = num(row.get("quantity_step"), "quantity_step", Decimal("0.0000001"))
            conversion = num(row.get("base_per_purchase_unit"), "base_per_purchase_unit", Decimal("0.0000001"))
            if qty % step:
                raise InputError("Số lượng không đúng bội đặt mua")
            base_qty = qty * conversion
            if base_qty != base_qty.to_integral_value():
                raise InputError("Sau quy đổi chưa thành đơn vị gốc nguyên; cần chọn lại đơn vị gốc")
            price = num(row.get("unit_price"), "unit_price", Decimal(0))
            if row.get("unit_price_is_final") is not True:
                raise InputError("Chưa xác nhận giá cuối theo lượng đặt/chiết khấu đã thỏa thuận")
            moq = num(row.get("moq"), "moq", Decimal(0))
            if qty < moq:
                issues.append(issue("below_moq", f"{sku}: lượng đặt thấp hơn MOQ", "error", index))
            rate = num(row.get("vat_rate"), "vat_rate", Decimal(0))
            if rate > 1:
                raise InputError("vat_rate dùng tỷ lệ 0..1, không nhập phần trăm dạng 8 hay 10")
            tax_mode = row.get("tax_mode")
            quoted = money(qty * price, precision)
            if tax_mode == "inclusive":
                gross = quoted
                net = money(gross / (1 + rate), precision)
                vat = gross - net
            elif tax_mode == "exclusive":
                net = quoted
                vat = money(net * rate, precision)
                gross = net + vat
            elif tax_mode == "not_applicable" and rate == 0:
                net, vat, gross = quoted, Decimal(0), quoted
            else:
                raise InputError("Chưa rõ giá gồm/chưa gồm thuế; không tự suy thuế suất")
            if row.get("declared_gross") not in (None, "") and num(row["declared_gross"], "declared_gross") != gross:
                issues.append(issue("amount_mismatch", f"{sku}: số tiền báo giá khác số tính lại", "error", index))
            expiry = None
            try:
                expiry = day(row.get("quote_valid_until"), "quote_valid_until")
                if expiry < order_date:
                    issues.append(issue("expired_quote", f"{sku}: báo giá đã hết hiệu lực", "error", index))
            except InputError as exc:
                issues.append(issue("quote_validity_unknown", str(exc), "error", index))
            eta, eta_basis = None, None
            try:
                if row.get("confirmed_arrival"):
                    eta = day(row["confirmed_arrival"], "confirmed_arrival")
                    eta_basis = "supplier_confirmed"
                elif row.get("lead_calendar") == "calendar_days":
                    lead = int(whole(row.get("lead_days"), "lead_days"))
                    basis = row.get("lead_basis")
                    if basis == "order_date":
                        start = order_date
                    elif basis in ("payment_date", "supplier_confirmed_date"):
                        start = day(row.get("lead_start_date"), "lead_start_date")
                    else:
                        raise InputError("Chưa rõ mốc bắt đầu tính giao hàng")
                    eta = start + timedelta(days=lead)
                    eta_basis = "calculated_not_supplier_commitment"
                else:
                    raise InputError("Chưa đủ lịch/mốc để tính ngày đến kho")
            except InputError as exc:
                issues.append(issue("arrival_unknown", f"{sku}: {exc}", row=index))
            if eta and eta < order_date:
                issues.append(issue("invalid_arrival", f"{sku}: ngày đến trước ngày đặt", "error", index))
            if eta and requested and eta > requested:
                issues.append(issue("late_arrival", f"{sku}: dự kiến không kịp ngày cần hàng", row=index))
            lines.append({"line_id": line_id, "pool_id": row.get("pool_id"), "sku": sku, "product_name": name, "purchase_unit": unit,
                          "qty": qty, "base_unit": base_unit, "base_qty": base_qty, "unit_price": price,
                          "currency": currency, "tax_mode": tax_mode, "vat_rate": rate,
                          "net": net, "vat": vat, "gross": gross,
                          "arrival": eta.isoformat() if eta else None, "arrival_basis": eta_basis,
                          "quote_valid_until": expiry.isoformat() if expiry else None})
            for key in totals:
                totals[key] += {"net": net, "vat": vat, "gross": gross}[key]
        except (InputError, TypeError) as exc:
            issues.append(issue("invalid_line", str(exc), "error", index))
    if "charges" not in data or not isinstance(data["charges"], list):
        issues.append(issue("charges_unknown", "Chưa xác nhận phí giao hàng/phụ phí; không coi là 0", "error"))
    else:
        for index, charge in enumerate(data["charges"], 1):
            try:
                if not isinstance(charge, dict):
                    raise InputError("Mỗi phụ phí phải là một đối tượng")
                name = text(charge.get("name"), "charge.name")
                if str(charge.get("currency", "")).upper() != currency or not currency:
                    raise InputError("Tiền tệ phụ phí không khớp PO")
                net = money(num(charge.get("net"), "charge.net"), precision)
                rate = num(charge.get("vat_rate"), "charge.vat_rate", Decimal(0))
                if rate > 1:
                    raise InputError("Thuế phụ phí phải có tỷ lệ 0..1")
                vat = money(net * rate, precision)
                totals["net"] += net
                totals["vat"] += vat
                totals["gross"] += net + vat
            except (InputError, TypeError) as exc:
                issues.append(issue("invalid_charge", str(exc), "error", index))
    if totals["gross"] < 0:
        issues.append(issue("negative_total", "Tổng thanh toán âm, cần kiểm tra chiết khấu/phụ phí", "error"))
    if data.get("declared_total") is not None:
        if num(data["declared_total"], "declared_total") != totals["gross"]:
            issues.append(issue("total_mismatch", "Tổng khai báo không khớp tổng tính lại", "error"))
    if data.get("budget_limit") is None:
        issues.append(issue("budget_not_provided", "Chưa có ngân sách để đối chiếu, chưa xác nhận quyền chi tiền"))
    elif totals["gross"] > num(data["budget_limit"], "budget_limit", Decimal(0)):
        issues.append(issue("over_budget", f"Tổng {totals['gross']} {currency}; ngân sách {data['budget_limit']}; vượt {totals['gross'] - num(data['budget_limit'], 'budget_limit', Decimal(0))}", "error"))
    comparisons = []
    if "replenishment_reference" in data:
        refs = data["replenishment_reference"]
        if not isinstance(refs, list) or not refs:
            issues.append(issue("invalid_reference", "Tham chiếu nhu cầu phải là danh sách không rỗng", "error"))
        else:
            ref_keys = set()
            for ref in refs:
                try:
                    pool = text(ref.get("pool_id"), "reference.pool_id")
                    sku = text(ref.get("sku"), "reference.sku")
                    unit = text(ref.get("base_unit"), "reference.base_unit")
                    key = (pool, sku, unit)
                    if key in ref_keys:
                        raise InputError("Trùng tham chiếu pool/SKU/đơn vị")
                    ref_keys.add(key)
                    target = whole(ref.get("target_base_qty"), "reference.target_base_qty")
                    actual = sum((line["base_qty"] for line in lines
                                  if (line["pool_id"], line["sku"], line["base_unit"]) == key), Decimal(0))
                    delta = actual - target
                    comparisons.append({"pool_id":pool, "sku":sku, "base_unit":unit,
                                        "target_base_qty":target, "po_base_qty":actual, "delta":delta})
                    if delta:
                        confirmed = ref.get("quantity_difference_confirmed") is True and bool(str(ref.get("difference_reason") or "").strip())
                        issues.append(issue("purchase_quantity_gap" if delta < 0 else "purchase_quantity_excess",
                                            f"{pool}/{sku}: PO {actual}, nhu cầu phân bổ {target}; "
                                            + (str(ref["difference_reason"]) if confirmed else "chưa có xác nhận chênh lệch"),
                                            "warning" if confirmed else "error"))
                except (InputError, TypeError, AttributeError) as exc:
                    issues.append(issue("invalid_reference", str(exc), "error"))
            for line in lines:
                if (line["pool_id"], line["sku"], line["base_unit"]) not in ref_keys:
                    issues.append(issue("unmatched_po_line", f"{line['sku']}: chưa ghép được với nhu cầu phân bổ", "error"))
    header["requested_arrival"] = requested.isoformat() if requested else None
    header["budget_limit"] = num(data["budget_limit"], "budget_limit", Decimal(0)) if data.get("budget_limit") is not None else None
    header["budget_overrun"] = max(Decimal(0), totals["gross"] - header["budget_limit"]) if header["budget_limit"] is not None else None
    header["rounding"] = data["rounding"]
    for optional in ("buyer", "ship_to", "recipient_contact", "prepared_by", "supplier_quote_id"):
        if data.get(optional) is not None:
            header[optional] = data[optional]
    return {"mode": "po", "document_status": "DRAFT_NOT_SENT",
            "status": "partial" if issues else "draft_ready_for_review",
            "header": {**header, "order_date": order_date.isoformat(), "currency_decimals": precision},
            "rows": lines, "totals": totals, "issues": issues, "purchase_comparison": comparisons,
            "totals_complete": not any(i["code"] in ("invalid_line", "charges_unknown", "invalid_charge") for i in issues),
            "assumptions": ["Không gộp tổng số lượng khác đơn vị thành một số.",
                            "Số tiền làm tròn theo từng dòng với HALF_UP; thuế suất lấy từ đầu vào.",
                            "Đề xuất/bản nháp không phải phê duyệt đặt mua hay thanh toán."]}


def encode_json(payload):
    return json.dumps(payload, ensure_ascii=False, indent=2,
                      default=lambda value: str(value) if isinstance(value, Decimal) else value).encode("utf-8")


def safe_csv_cell(value):
    value = "" if value is None else str(value)
    probe = value.lstrip()
    if probe.startswith(("=", "+", "@", "-", "\t", "\r")):
        try:
            numeric = Decimal(probe)
            if numeric.is_finite():
                return value
        except InvalidOperation:
            pass
        return "'" + value
    return value


def export(report, source_path, outdir, overwrite=False):
    root = Path(outdir).resolve()
    root.mkdir(parents=True, exist_ok=True)
    filenames = ("ket-qua.json", "chi-tiet.csv", "ket-qua.xlsx")
    destinations = [root / name for name in filenames]
    for target in destinations:
        if target.resolve().parent != root or target.resolve() == Path(source_path).resolve():
            raise InputError("Đầu ra vượt thư mục hoặc trùng tệp đầu vào")
        if target.exists() and not overwrite:
            raise InputError("Đã có tệp kết quả; chọn thư mục mới hoặc --overwrite khi thực sự muốn ghi đè")
    rows = report["rows"]
    headers = list(rows[0]) if rows else ["message"]
    values = [[row.get(header) for header in headers] for row in rows]
    csv_text = io.StringIO(newline="")
    writer = csv.writer(csv_text)
    writer.writerow(headers)
    writer.writerows([[safe_csv_cell(value) for value in row] for row in values])
    issues = report["issues"]
    summary = [["Trạng thái", report["status"]], ["Chứng từ", report.get("document_status", "Đề xuất, chưa đặt mua")],
               ["Tệp đầu vào", str(Path(source_path).resolve())]]
    summary.extend([[key, str(value) if value is not None else "Chưa cung cấp"] for key,value in report.get("header", {}).items()])
    if report.get("as_of"):
        summary.append(["Ngày chốt tồn", report["as_of"]])
    summary.extend([["Giả định", value] for value in report.get("assumptions", [])])
    if "totals" in report:
        summary.append(["Tổng đầy đủ mọi dòng/phụ phí", report["totals_complete"]])
        summary.append(["Lưu ý", "Tổng chỉ gồm các dòng/phụ phí tính được; luôn xem bảng cần kiểm tra."])
        summary.extend([[key, str(value)] for key, value in report["totals"].items()])
    sheets = [{"name": "Chi tiet", "headers": headers, "rows": [[str(v) if isinstance(v, Decimal) else v for v in row] for row in values]},
              {"name": "Thong tin", "headers": ["Mục", "Nội dung"], "rows": summary},
              {"name": "Can kiem tra", "headers": ["code", "detail", "severity", "row"],
               "rows": [[entry.get(key) for key in ("code", "detail", "severity", "row")] for entry in issues]}]
    if report.get("purchase_comparison"):
        comparison_headers = ["pool_id","sku","base_unit","target_base_qty","po_base_qty","delta"]
        sheets.append({"name":"Doi chieu nhu cau", "headers":comparison_headers,
                       "rows":[[str(item[key]) if isinstance(item[key],Decimal) else item[key]
                                for key in comparison_headers] for item in report["purchase_comparison"]]})
    temp_paths = []
    try:
        payloads = (encode_json(report), csv_text.getvalue().encode("utf-8-sig"))
        for payload, destination in zip(payloads, destinations[:2]):
            with tempfile.NamedTemporaryFile(dir=root, delete=False) as handle:
                temp_paths.append(Path(handle.name))
                handle.write(payload)
            os.replace(temp_paths[-1], destination)
            temp_paths.pop()
        with tempfile.NamedTemporaryFile(dir=root, suffix=".xlsx", delete=False) as handle:
            temp_paths.append(Path(handle.name))
        sheetio.write_xlsx(str(temp_paths[-1]), sheets)
        os.replace(temp_paths[-1], destinations[2])
        temp_paths.pop()
    finally:
        for temporary in temp_paths:
            temporary.unlink(missing_ok=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Tính bổ sung hàng hoặc lập PO dự thảo, xử lý cục bộ.")
    parser.add_argument("mode", choices=("replenish", "po"))
    parser.add_argument("input", help="JSON đã chuẩn hóa và đối chiếu với file gốc")
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args(argv)
    try:
        with open(args.input, "rb") as handle:
            raw = handle.read(16 * 1024 * 1024 + 1)
        if len(raw) > 16 * 1024 * 1024:
            raise InputError("Đầu vào lớn hơn giới hạn 16 MiB")
        data = json.loads(raw.decode("utf-8-sig"), parse_float=Decimal)
        if not isinstance(data, dict):
            raise InputError("Đầu vào phải là đối tượng JSON")
        result = replenish(data) if args.mode == "replenish" else build_po(data)
        export(result, args.input, args.out_dir, args.overwrite)
    except (OSError, InputError, ValueError, TypeError, KeyError) as exc:
        parser.exit(2, f"Chưa thể tính: {exc}\n")
    print(json.dumps({"status": result["status"], "rows": len(result["rows"]),
                      "issues": len(result["issues"]), "out_dir": str(Path(args.out_dir).resolve())},
                     ensure_ascii=False))
    return 2 if any(item["severity"] == "error" for item in result["issues"]) else 0


if __name__ == "__main__":
    raise SystemExit(main())
