"""Validate normalized campaign-day CSV and produce local Ads reports. No network."""
import argparse
import csv
import json
import math
from datetime import date, datetime
from pathlib import Path

METRICS = ("spend_vnd", "ads_revenue_vnd", "ads_orders", "impressions", "clicks", "daily_budget_vnd")
HEADERS = ("date", "shop_id", "campaign_id", "campaign_name", *METRICS, "source", "exported_at")


def number(value, name):
    if value is None or str(value).strip() == "":
        return None
    text = str(value).strip()
    if "," in text or "_" in text:
        raise ValueError(f"{name}: require ungrouped numeric value")
    result = float(text)
    if not math.isfinite(result) or result < 0:
        raise ValueError(f"{name}: require finite nonnegative value")
    if name.split()[-1] in METRICS and not result.is_integer():
        raise ValueError(f"{name}: require whole VND/count")
    return int(result) if result.is_integer() else result


def ratio(top, bottom):
    return top / bottom if top is not None and bottom is not None and bottom > 0 else None


def indicators(item):
    return {
        "roas": ratio(item["ads_revenue_vnd"], item["spend_vnd"]),
        "ctr": ratio(item["clicks"], item["impressions"]),
        "cpc_vnd": ratio(item["spend_vnd"], item["clicks"]),
        "cvr": ratio(item["ads_orders"], item["clicks"]),
        "cpa_vnd": ratio(item["spend_vnd"], item["ads_orders"]),
    }


def validate_config(config):
    shop = config.get("shop_id")
    if not isinstance(shop, str) or not shop.strip():
        raise ValueError("config: shop_id must be a nonblank string")
    if config.get("grain") != "campaign_day" or config.get("currency") != "VND":
        raise ValueError("config: require campaign_day and VND")
    if config.get("mode") != "recommend_only":
        raise ValueError("config: only recommend_only is supported")
    for key in ("target_roas", "break_even_roas", "shop_daily_budget_cap_vnd", "campaign_daily_budget_cap_vnd"):
        value = number(config.get(key), key)
        if value is not None and value <= 0:
            raise ValueError(f"{key}: must be positive or null")
        if key.endswith("_vnd") and value is not None and not float(value).is_integer():
            raise ValueError(f"{key}: require whole VND")
        config[key] = value
    excluded = config.get("excluded_campaign_ids", [])
    if not isinstance(excluded, list) or any(not isinstance(v, str) for v in excluded):
        raise ValueError("excluded_campaign_ids: require a list of string IDs")
    return config


def status(row, config):
    if row["campaign_id"] in config.get("excluded_campaign_ids", []):
        return "Excluded from budget recommendations"
    if row["spend_vnd"] is None or row["ads_revenue_vnd"] is None:
        return "Missing spend/revenue"
    if row["spend_vnd"] == 0:
        return "No spend; ROAS undefined"
    if config["break_even_roas"] and row["roas"] < config["break_even_roas"]:
        return "Review below break-even; no automatic action"
    if config["target_roas"] is None:
        return "Await target ROAS"
    if row["roas"] < config["target_roas"]:
        return "Review below target; no automatic action"
    return "Target met; inspect stock, attribution delay and budget before action"


def analyze(input_path, config):
    config = validate_config(dict(config))
    rows, seen, warnings = [], set(), []
    with Path(input_path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None or set(reader.fieldnames) != set(HEADERS) or len(reader.fieldnames) != len(HEADERS):
            raise ValueError("CSV headers do not match the documented schema")
        for line, raw in enumerate(reader, 2):
            if None in raw or any(v is None for v in raw.values()):
                raise ValueError(f"line {line}: malformed CSV row")
            if not any(v.strip() for v in raw.values()):
                continue
            row = {k: v.strip() for k, v in raw.items()}
            for key in ("date", "shop_id", "campaign_id", "campaign_name", "source", "exported_at"):
                if not row[key]:
                    raise ValueError(f"line {line}: missing {key}")
            day = date.fromisoformat(row["date"])
            if day.isoformat() != row["date"]:
                raise ValueError(f"line {line}: require ISO date")
            stamp = datetime.fromisoformat(row["exported_at"].replace("Z", "+00:00"))
            if stamp.tzinfo is None:
                raise ValueError(f"line {line}: exported_at requires timezone")
            if row["shop_id"] != config["shop_id"]:
                raise ValueError(f"line {line}: wrong shop")
            key = (row["date"], row["shop_id"], row["campaign_id"])
            if key in seen:
                raise ValueError(f"line {line}: duplicate campaign-day key")
            seen.add(key)
            for metric in METRICS:
                row[metric] = number(row[metric], f"line {line} {metric}")
            if row["clicks"] is not None and row["impressions"] is not None and row["clicks"] > row["impressions"]:
                warnings.append(f"line {line}: clicks exceed impressions; reconcile source definitions")
            row.update(indicators(row))
            row["status"] = status(row, config)
            cap = config["campaign_daily_budget_cap_vnd"]
            if cap and row["daily_budget_vnd"] is not None and row["daily_budget_vnd"] > cap:
                warnings.append(f"line {line}: campaign budget exceeds configured cap; review only")
            rows.append(row)
    days = []
    for day in sorted({r["date"] for r in rows}):
        group = [r for r in rows if r["date"] == day]
        totals = {"date": day, "campaigns": len(group), "missing": {}}
        for key in METRICS:
            missing = sum(r[key] is None for r in group)
            totals["missing"][key] = missing
            totals[key] = None if missing else sum(r[key] for r in group)
        totals.update(indicators(totals))
        cap = config["shop_daily_budget_cap_vnd"]
        if cap and totals["daily_budget_vnd"] is not None and totals["daily_budget_vnd"] > cap:
            warnings.append(f"{day}: sum of campaign budgets exceeds shop cap; review only")
        days.append(totals)
    if not rows:
        warnings.append("No campaign-day data supplied; totals remain absent")
    return {"shop_id": config["shop_id"], "grain": "campaign_day", "mode": "recommend_only", "rows": rows, "daily_totals": days, "warnings": warnings}


def safe_text(value):
    if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + value
    return "" if value is None else value


def write_report(report, output_dir):
    destination = Path(output_dir)
    if destination.exists() and any(destination.iterdir()):
        raise ValueError("Output directory must be empty; refusing to overwrite reports")
    destination.mkdir(parents=True, exist_ok=True)
    fields = [*HEADERS, "roas", "ctr", "cpc_vnd", "cvr", "cpa_vnd", "status"]
    with (destination / "analysis.json").open("x", encoding="utf-8") as stream:
        json.dump(report, stream, ensure_ascii=False, indent=2, allow_nan=False)
    with (destination / "analysis.csv").open("x", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows({k: safe_text(r[k]) for k in fields} for r in report["rows"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    try:
        config = json.loads(Path(args.config).read_text(encoding="utf-8-sig"))
        report = analyze(args.input, config)
        write_report(report, args.output_dir)
        print(json.dumps({"rows": len(report["rows"]), "days": len(report["daily_totals"]), "warnings": len(report["warnings"])}, ensure_ascii=False))
    except (ValueError, OSError, KeyError, TypeError) as error:
        parser.exit(2, f"Input/output error: {error}\n")


if __name__ == "__main__":
    main()
