"""Offline financial, inventory and safety regression tests for the VN draft helper."""
import ast
import contextlib
from copy import deepcopy
import csv
from decimal import Decimal as D
import io
import json
from pathlib import Path
import re
import socket
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/"skills/ecom-vn-po-build"
sys.path.insert(0,str(SKILL/"scripts"))
import procurement as p

def pool_data():
    return {"as_of":"2026-12-13","pools":[{
        "pool_id":"HCM_SHARED","sku":"DEMO-A","base_unit":"chiếc",
        "stock_basis":"physical_gross","physical_qty":100,"reserved_qty":20,
        "damaged_qty":5,"sample_qty":5,"other_hold_qty":0,"deductions_disjoint":True,
        "sold_qty":140,"observed_days":14,"sales_window_representative":True,
        "lead_days":5,"review_days":7,"safety_qty":10,"calendar":"calendar_days",
        "order_multiple_base":6,"moq_base":12,
        "incoming":[{"incoming_id":"PO-OLD-1-L1","open_qty":20,"eta":"2026-12-16","status":"confirmed"}]}]}

def po_data():
    return {"po_no":"DRAFT-DEMO-001","supplier":"Nhà cung cấp giả lập","warehouse_id":"HCM",
        "currency":"VND","payment_terms":"Theo thỏa thuận giả lập","delivery_terms":"Giao tới kho",
        "order_date":"2026-12-13","currency_decimals":0,"rounding":"half_up_per_line",
        "requested_arrival":"2026-12-20","charges":[],"budget_limit":300000,
        "lines":[{"line_id":"1","sku":"DEMO-A","product_name":"Sản phẩm giả lập",
        "purchase_unit":"thùng","price_unit":"thùng","base_unit":"chiếc","qty":2,
        "quantity_step":1,"base_per_purchase_unit":6,"unit_price":100000,"unit_price_is_final":True,
        "currency":"VND","moq":1,"tax_mode":"not_applicable","vat_rate":0,
        "quote_valid_until":"2026-12-31","lead_calendar":"calendar_days","lead_basis":"order_date","lead_days":3}]}

def codes(result):
    return {item["code"] for item in result["issues"]}


class InventoryTests(unittest.TestCase):
    def test_shared_pool_net_stock_and_pack_rounding(self):
        report=p.replenish(pool_data()); row=report["rows"][0]
        self.assertEqual(row["available_qty"],70)
        self.assertEqual(row["target_qty"],130)
        self.assertEqual(row["eligible_incoming_qty"],20)
        self.assertEqual(row["shortage_qty"],40)
        self.assertEqual(row["suggested_purchase_base"],42)

    def test_duplicate_pool_snapshots_are_not_summed(self):
        data=pool_data();data["pools"].append(deepcopy(data["pools"][0]))
        report=p.replenish(data)
        self.assertEqual(report["rows"],[])
        self.assertIn("invalid_pool",codes(report))

    def test_available_net_does_not_deduct_holds_again(self):
        data=pool_data();data["pools"][0].update(stock_basis="available_net",available_qty=70)
        self.assertEqual(p.replenish(data)["rows"][0]["available_qty"],70)

    def test_overlap_must_be_confirmed_before_subtraction(self):
        data=pool_data();data["pools"][0]["deductions_disjoint"]=False
        self.assertEqual(p.replenish(data)["rows"],[])

    def test_moq_does_not_create_purchase_when_stock_is_enough(self):
        data=pool_data();data["pools"][0].update(physical_qty=300,moq_base=1000)
        self.assertEqual(p.replenish(data)["rows"][0]["suggested_purchase_base"],0)

    def test_overdue_and_late_incoming_are_not_counted(self):
        for eta,code in (("2026-12-13","incoming_overdue"),("2027-01-01","incoming_after_horizon")):
            data=pool_data();data["pools"][0]["incoming"][0]["eta"]=eta
            report=p.replenish(data)
            self.assertEqual(report["rows"][0]["eligible_incoming_qty"],0)
            self.assertIn(code,codes(report))

    def test_duplicate_incoming_id_is_not_counted_twice(self):
        data=pool_data();data["pools"][0]["incoming"]*=2
        self.assertEqual(p.replenish(data)["rows"],[])

    def test_received_cancelled_and_unconfirmed_shipments_are_excluded(self):
        for state in ("received","cancelled","pending"):
            data=pool_data();data["pools"][0]["incoming"][0]["status"]=state
            self.assertEqual(p.replenish(data)["rows"][0]["eligible_incoming_qty"],0)

    def test_stockout_can_precede_an_otherwise_sufficient_receipt(self):
        data=pool_data();row=data["pools"][0]
        row.update(stock_basis="available_net",available_qty=10)
        row["incoming"][0].update(open_qty=200,eta="2026-12-20")
        result=p.replenish(data)
        self.assertEqual(result["rows"][0]["suggested_purchase_base"],0)
        self.assertIn("stockout_before_replenishment",codes(result))

    def test_missing_safety_is_unknown_not_zero(self):
        data=pool_data();del data["pools"][0]["safety_qty"]
        self.assertEqual(p.replenish(data)["rows"],[])

    def test_unrepresentative_sales_is_scenario_only(self):
        data=pool_data();data["pools"][0]["sales_window_representative"]=False
        self.assertIn("demand_scenario_only",codes(p.replenish(data)))

    def test_zero_sales_does_not_divide_by_zero(self):
        data=pool_data();data["pools"][0].update(sold_qty=0,safety_qty=0)
        self.assertEqual(p.replenish(data)["rows"][0]["suggested_purchase_base"],0)

    def test_fractional_daily_demand_does_not_round_target_up_twice(self):
        data=pool_data()
        data["pools"][0].update(stock_basis="available_net",available_qty=1,
            sold_qty=1,observed_days=6,lead_days=6,review_days=0,safety_qty=0,
            order_multiple_base=1,moq_base=0,incoming=[])
        report=p.replenish(data)
        self.assertEqual(report["rows"][0]["target_qty"],1)
        self.assertEqual(report["rows"][0]["suggested_purchase_base"],0)
        self.assertNotIn("stockout_before_replenishment",codes(report))

    def test_extreme_horizon_is_rejected_without_large_loop(self):
        data=pool_data();data["pools"][0]["lead_days"]=1000000
        self.assertEqual(p.replenish(data)["rows"],[])


class PurchaseTests(unittest.TestCase):
    def test_po_prices_purchase_unit_not_converted_base_quantity(self):
        report=p.build_po(po_data())
        self.assertEqual(report["rows"][0]["base_qty"],12)
        self.assertEqual(report["totals"]["gross"],200000)
        self.assertEqual(report["document_status"],"DRAFT_NOT_SENT")
        self.assertEqual(report["status"],"draft_ready_for_review")

    def test_inclusive_and_exclusive_tax_are_not_double_added(self):
        for mode,price in (("exclusive",100000),("inclusive",110000)):
            data=po_data();data["lines"][0].update(tax_mode=mode,vat_rate="0.10",unit_price=price)
            result=p.build_po(data)
            self.assertEqual(result["totals"],{"net":D(200000),"vat":D(20000),"gross":D(220000)})

    def test_unknown_tax_and_mixed_currency_are_isolated(self):
        for update in ({"tax_mode":None},{"currency":"USD"},{"price_unit":"chiếc"}):
            data=po_data();data["lines"][0].update(update)
            report=p.build_po(data)
            self.assertEqual(report["rows"],[])
            self.assertFalse(report["totals_complete"])
            self.assertIn("invalid_line",codes(report))

    def test_invalid_quantity_and_order_step_are_blocked(self):
        for qty in (-1,0,"1.5"):
            data=po_data();data["lines"][0]["qty"]=qty
            self.assertEqual(p.build_po(data)["rows"],[])

    def test_below_moq_expired_quote_and_over_budget_are_flagged(self):
        data=po_data();data["lines"][0].update(moq=3,quote_valid_until="2026-01-01")
        data["budget_limit"]=100000
        self.assertTrue({"below_moq","expired_quote","over_budget"}<=codes(p.build_po(data)))

    def test_missing_payment_date_does_not_invent_delivery_or_drop_money(self):
        data=po_data();data["lines"][0]["lead_basis"]="payment_date"
        report=p.build_po(data)
        self.assertIsNone(report["rows"][0]["arrival"])
        self.assertEqual(report["totals"]["gross"],200000)
        self.assertIn("arrival_unknown",codes(report))

    def test_working_day_calendar_is_not_guessed(self):
        data=po_data();data["lines"][0]["lead_calendar"]="working_days"
        report=p.build_po(data)
        self.assertIsNone(report["rows"][0]["arrival"])
        self.assertIn("arrival_unknown",codes(report))

    def test_duplicate_line_id_and_declared_amount_mismatch(self):
        data=po_data();data["lines"].append(deepcopy(data["lines"][0]))
        report=p.build_po(data)
        self.assertEqual(len(report["rows"]),1)
        self.assertFalse(report["totals_complete"])
        data=po_data();data["lines"][0]["declared_gross"]=1
        data["declared_total"]=1
        self.assertTrue({"amount_mismatch","total_mismatch"}<=codes(p.build_po(data)))

    def test_missing_charges_not_silently_zero_and_charge_currency_checked(self):
        data=po_data();del data["charges"]
        report=p.build_po(data)
        self.assertFalse(report["totals_complete"])
        self.assertIn("charges_unknown",codes(report))
        data=po_data();data["charges"]=[{"name":"Phí giả lập","net":1000,"vat_rate":0,"currency":"USD"}]
        self.assertIn("invalid_charge",codes(p.build_po(data)))

    def test_decimal_rounding_has_no_binary_float_error(self):
        data=po_data();data.update(currency_decimals=2)
        data["lines"][0].update(qty=1,unit_price="0.105",tax_mode="exclusive",vat_rate="0.10")
        self.assertEqual(p.build_po(data)["totals"],{"net":D(".11"),"vat":D(".01"),"gross":D(".12")})

    def test_linked_replenishment_reports_quantity_gap_instead_of_silent_partial_order(self):
        data=po_data();data["lines"][0]["pool_id"]="HCM_SHARED"
        data["replenishment_reference"]=[{"pool_id":"HCM_SHARED","sku":"DEMO-A","base_unit":"chiếc","target_base_qty":42}]
        report=p.build_po(data)
        self.assertIn("purchase_quantity_gap",codes(report))
        self.assertEqual(report["purchase_comparison"][0]["delta"],-30)
        self.assertTrue(any(i["severity"]=="error" for i in report["issues"]))
        data["lines"][0]["qty"]=7
        report=p.build_po(data)
        self.assertNotIn("purchase_quantity_gap",codes(report))
        self.assertEqual(report["totals"]["gross"],700000)
        self.assertIn("over_budget",codes(report))

    def test_partial_purchase_needs_explicit_reason_and_confirmation(self):
        data=po_data();data["lines"][0]["pool_id"]="HCM_SHARED"
        data["replenishment_reference"]=[{"pool_id":"HCM_SHARED","sku":"DEMO-A","base_unit":"chiếc",
            "target_base_qty":42,"quantity_difference_confirmed":True,"difference_reason":"Giả lập: mua một phần theo ngân sách đã chốt"}]
        report=p.build_po(data)
        self.assertEqual(next(i for i in report["issues"] if i["code"]=="purchase_quantity_gap")["severity"],"warning")

    def test_line_supplier_or_warehouse_conflict_is_not_silently_ignored(self):
        for update in ({"supplier":"Nhà cung cấp khác"},{"warehouse_id":"Kho khác"}):
            data=po_data();data["lines"][0].update(update)
            self.assertEqual(p.build_po(data)["rows"],[])

    def test_export_preserves_draft_header_and_link_comparison(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            root=Path(tmp);source=root/"input.json";source.write_text("{}")
            data=po_data();data["lines"][0]["pool_id"]="HCM_SHARED"
            data["replenishment_reference"]=[{"pool_id":"HCM_SHARED","sku":"DEMO-A","base_unit":"chiếc","target_base_qty":42}]
            p.export(p.build_po(data),source,root/"out")
            with zipfile.ZipFile(root/"out/ket-qua.xlsx") as z:
                combined="".join(z.read(name).decode("utf-8") for name in z.namelist() if name.endswith(".xml"))
            self.assertIn(data["payment_terms"],combined)
            self.assertIn(data["delivery_terms"],combined)
            self.assertIn("Doi chieu nhu cau",combined)


class SafetyTests(unittest.TestCase):
    def test_non_finite_ambiguous_and_extreme_numbers_are_rejected(self):
        for value in ("NaN","Infinity","1,000","1e999999"):
            with self.subTest(value=value),self.assertRaises(p.InputError):
                p.num(value,"test")

    def test_csv_formula_text_is_escaped_but_negative_numbers_are_preserved(self):
        for value in ("=SUM(A1:A2)","+CMD","@SUM(A1:A2)","-ABC","\t=1+1"):
            self.assertTrue(p.safe_csv_cell(value).startswith("'"))
        self.assertEqual(p.safe_csv_cell("-10"),"-10")

    def test_export_is_local_and_does_not_overwrite_or_touch_source(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            root=Path(tmp); source=root/"input.json";source.write_text("{}",encoding="utf-8")
            report=p.build_po(po_data())
            with patch("socket.create_connection",side_effect=AssertionError("Network")):
                p.export(report,source,root/"out")
            self.assertTrue((root/"out/ket-qua.xlsx").is_file())
            self.assertEqual(source.read_text(),"{}")
            with zipfile.ZipFile(root/"out/ket-qua.xlsx") as z:
                self.assertIsNone(z.testzip())
            with self.assertRaises(p.InputError):p.export(report,source,root/"out")
            source2=root/"out/ket-qua.json"
            with self.assertRaises(p.InputError):p.export(report,source2,root/"out",True)

    def test_cli_smoke_for_both_modes_without_network(self):
        for mode,data in (("replenish",pool_data()),("po",po_data())):
            with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
                root=Path(tmp);source=root/"input.json"
                source.write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
                with patch("socket.create_connection",side_effect=AssertionError("Network")), \
                     contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(p.main([mode,str(source),"--out-dir",str(root/"out")]),0)
                result=json.loads((root/"out/ket-qua.json").read_text(encoding="utf-8"))
                self.assertTrue(result["rows"])

    def test_metadata_links_and_no_network_or_process_modules(self):
        body=(SKILL/"SKILL.md").read_text(encoding="utf-8")
        match=re.match(r'---\nname: ([a-z0-9-]+)\ndescription: ("[^"\n<>]+")\n---',body)
        self.assertIsNotNone(match);self.assertEqual(match[1],SKILL.name)
        self.assertLessEqual(len(json.loads(match[2])),1024)
        for doc in [SKILL/"SKILL.md",*list((SKILL/"references").glob("*.md"))]:
            body=doc.read_text(encoding="utf-8")
            for target in re.findall(r'\]\(([^)]+)\)',body):
                if not target.startswith(("http://","https://","#")):
                    self.assertTrue((doc.parent/target).is_file())
        for script in (SKILL/"scripts").glob("*.py"):
            tree=ast.parse(script.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node,ast.Import):
                    for name in node.names:
                        self.assertNotIn(name.name.split(".")[0],{"socket","http","subprocess","requests","ctypes"})
                        self.assertNotEqual(name.name,"urllib.request")
                if isinstance(node,ast.Attribute):
                    self.assertNotIn(node.attr,{"environ","system","popen","getenv"})

    def test_excel_includes_budget_dates_and_inventory_cutoff(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            root=Path(tmp);source=root/"input.json";source.write_text("{}")
            data=po_data();data["lines"][0]["qty"]=7
            report=p.build_po(data)
            self.assertEqual(report["header"]["budget_overrun"],400000)
            self.assertEqual(report["rows"][0]["quote_valid_until"],"2026-12-31")
            p.export(report,source,root/"po")
            with zipfile.ZipFile(root/"po/ket-qua.xlsx") as z:
                xml="".join(z.read(name).decode("utf-8") for name in z.namelist() if name.endswith(".xml"))
            for expected in ("budget_limit","budget_overrun","400000","300000","2026-12-31","2026-12-20","HALF_UP"):
                self.assertIn(expected,xml)
            p.export(p.replenish(pool_data()),source,root/"stock")
            with zipfile.ZipFile(root/"stock/ket-qua.xlsx") as z:
                xml="".join(z.read(name).decode("utf-8") for name in z.namelist() if name.endswith(".xml"))
            self.assertIn("Ngày chốt tồn",xml)
            self.assertIn("2026-12-13",xml)

    def test_actual_python_exit_code_is_two_for_over_budget_draft(self):
        import subprocess
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            root=Path(tmp);data=po_data();data["lines"][0]["qty"]=7
            source=root/"input.json";source.write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
            run=subprocess.run([sys.executable,"-X","utf8",str(SKILL/"scripts/procurement.py"),
                                "po",str(source),"--out-dir",str(root/"out")],
                               capture_output=True,text=True,encoding="utf-8")
            self.assertEqual(run.returncode,2,run.stderr)
            self.assertTrue((root/"out/ket-qua.xlsx").is_file())


if __name__=="__main__":unittest.main(verbosity=2)
