"""Smoke tests for the selected, local-only Shopee operations skills."""
import ast
import csv
import importlib.util
import json
from pathlib import Path
import re
import socket
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "skills"


class SkillTests(unittest.TestCase):
    def load_script(self, skill, filename, name):
        directory = INSTALL / skill / "scripts"
        sys.path.insert(0, str(directory))
        spec = importlib.util.spec_from_file_location(name, directory / filename)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_eight_skills_have_valid_metadata_licenses_and_local_references(self):
        folders = list(INSTALL.iterdir())
        self.assertEqual(len(folders), 8)
        for folder in folders:
            text = (folder / "SKILL.md").read_text(encoding="utf-8")
            match = re.match(r'---\nname: ([a-z0-9-]+)\ndescription: ("[^"\n]+")\n---', text)
            self.assertIsNotNone(match, folder.name)
            self.assertEqual(match[1], folder.name)
            self.assertLessEqual(len(match[1]), 64)
            self.assertTrue(json.loads(match[2]))
            self.assertNotIn("[TODO:", text)
            self.assertTrue((folder / "LICENSE").is_file())
            self.assertTrue((folder / "agents/openai.yaml").is_file())
            for target in re.findall(r'\]\(([^)]+)\)', text):
                if not target.startswith(("http://", "https://")):
                    self.assertTrue((folder / target).is_file(), target)

    def test_installed_scripts_have_no_network_process_or_credential_operations(self):
        forbidden = {"socket", "subprocess", "http", "requests", "ctypes", "importlib"}
        for script in (p for name in ("shopee-vn-data-prep","shopee-vn-performance-review","ecom-vn-po-build")
                       for p in (INSTALL/name).rglob("*.py")):
            tree = ast.parse(script.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for item in node.names:
                        self.assertNotIn(item.name.split(".")[0], forbidden, str(script))
                        self.assertNotEqual(item.name, "urllib.request")
                elif isinstance(node, ast.ImportFrom):
                    self.assertNotIn((node.module or "").split(".")[0], forbidden, str(script))
                elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                    self.assertNotIn(node.func.attr, {"system", "popen", "getenv"}, str(script))
                elif isinstance(node, ast.Attribute):
                    self.assertNotEqual(node.attr, "environ", str(script))

    def test_cleaning_preserves_different_shops_and_quarantines_missing_fields(self):
        module = self.load_script("shopee-vn-data-prep", "clean_table.py", "clean_test")
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            root = Path(tmp)
            input_path, output, errors = root/"raw.csv", root/"clean.csv", root/"errors.csv"
            with input_path.open("w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["shop", "order_id", "sku", "date", "price"])
                writer.writerows([
                    ["Shop A", "1", "A", "2026-12-01", 100000],
                    ["Shop A", "1", "A", "2026-12-01", 100000],
                    ["Shop B", "1", "A", "2026-12-01", 200000],
                    ["Shop B", "2", "", "2026-12-01", 300000],
                ])
            with patch("socket.create_connection", side_effect=AssertionError("Unexpected network")):
                module.main([str(input_path), "--require", "sku,date,price",
                             "--dedupe-on", "shop,order_id,sku", "--out", str(output),
                             "--quarantine", str(errors)])
            with output.open(encoding="utf-8-sig") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(len(rows), 2)
            self.assertEqual({row["shop"] for row in rows}, {"Shop A", "Shop B"})
            with errors.open(encoding="utf-8-sig") as f:
                self.assertEqual(len(list(csv.DictReader(f))), 1)

    def test_ads_metrics_use_ratios_of_totals_and_zero_denominator_is_unknown(self):
        module = self.load_script("shopee-vn-performance-review", "roi_review.py", "roi_test")
        records = [
            {"campaign":"A", "spend":10, "revenue":100, "clicks":10, "impressions":100,
             "orders":1, "units":1, "cost":20, "refund":0},
            {"campaign":"A", "spend":90, "revenue":300, "clicks":30, "impressions":300,
             "orders":3, "units":3, "cost":20, "refund":0},
        ]
        with patch("socket.create_connection", side_effect=AssertionError("Unexpected network")):
            result = module.aggregate(records, "campaign", "unit", 0)["A"]
        self.assertEqual(result["roas"], 4)
        self.assertEqual(result["ctr"], 0.1)
        self.assertEqual(result["cvr"], 0.1)
        self.assertIsNone(module.safe_div(10, 0))
        self.assertIsNone(module.safe_div(None, 10))


if __name__ == "__main__":
    unittest.main(verbosity=2)
