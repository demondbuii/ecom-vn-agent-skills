import csv
import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "skills/ads-shopee-auto/scripts/analyze_ads.py"
spec = importlib.util.spec_from_file_location("ads", MODULE)
ads = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ads)


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "input.csv"
        self.config = {"shop_id": "shop-a", "grain": "campaign_day", "currency": "VND", "mode": "recommend_only", "target_roas": 5}
        self.row = dict(zip(ads.HEADERS, ["2026-01-01", "shop-a", "000123", "Synthetic campaign", 100000, 400000, 4, 1000, 50, 200000, "synthetic test", "2026-01-02T01:00:00+07:00"]))

    def run_rows(self, rows):
        with self.path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=ads.HEADERS)
            writer.writeheader()
            writer.writerows(rows)
        return ads.analyze(self.path, self.config)

    def test_ratios_and_weighted_totals(self):
        report = self.run_rows([self.row, dict(self.row, campaign_id="b", spend_vnd=300000, ads_revenue_vnd=300000)])
        self.assertEqual(report["daily_totals"][0]["roas"], 1.75)
        self.assertEqual(report["rows"][0]["cpc_vnd"], 2000)
        self.assertEqual(report["rows"][0]["ctr"], 0.05)
        self.assertEqual(report["rows"][0]["campaign_id"], "000123")

    def test_missing_is_not_zero(self):
        report = self.run_rows([self.row, dict(self.row, campaign_id="b", ads_revenue_vnd="")])
        self.assertIsNone(report["daily_totals"][0]["ads_revenue_vnd"])
        self.assertIsNone(report["daily_totals"][0]["roas"])
        self.assertEqual(report["daily_totals"][0]["missing"]["ads_revenue_vnd"], 1)

    def test_zero_denominator(self):
        report = self.run_rows([dict(self.row, spend_vnd=0, clicks=0, ads_orders=0)])
        self.assertIsNone(report["rows"][0]["roas"])
        self.assertIsNone(report["rows"][0]["cpa_vnd"])

    def test_duplicate_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.run_rows([self.row, self.row])

    def test_wrong_shop_rejected(self):
        with self.assertRaisesRegex(ValueError, "wrong shop"):
            self.run_rows([dict(self.row, shop_id="other")])

    def test_bad_numbers_rejected(self):
        for value in ("NaN", "inf", "-1", "100,000", "1.5"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.run_rows([dict(self.row, spend_vnd=value)])

    def test_days_not_combined_as_snapshots(self):
        report = self.run_rows([self.row, dict(self.row, date="2026-01-02")])
        self.assertEqual(len(report["daily_totals"]), 2)
        self.assertEqual(report["daily_totals"][0]["daily_budget_vnd"], 200000)

    def test_csv_formula_and_no_overwrite(self):
        report = self.run_rows([dict(self.row, campaign_name="=HYPERLINK(1)")])
        output = Path(self.tmp.name) / "result"
        ads.write_report(report, output)
        with (output / "analysis.csv").open(encoding="utf-8-sig", newline="") as stream:
            row = next(csv.DictReader(stream))
        self.assertEqual(row["campaign_name"], "'=HYPERLINK(1)")
        with self.assertRaises(ValueError):
            ads.write_report(report, output)

    def test_empty_data(self):
        report = self.run_rows([])
        self.assertEqual(report["daily_totals"], [])
        self.assertTrue(report["warnings"])

    def test_config_cannot_enable_actions(self):
        self.config["mode"] = "auto"
        with self.assertRaises(ValueError):
            self.run_rows([self.row])


if __name__ == "__main__":
    unittest.main()
