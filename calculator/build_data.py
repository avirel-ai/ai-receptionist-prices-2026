"""Rebuild calculator/data.json from ai-receptionist-prices-2026.csv (monthly published prices only)."""
import csv, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
rows = []
for x in csv.DictReader(open(root / "ai-receptionist-prices-2026.csv", encoding="utf-8")):
    if x["kind"] == "per month" and x["currency"] in ("€", "$", "£", "A$") and x["amount"]:
        rows.append({"v": x["vendor"], "p": x["published_entry_price"], "c": x["currency"], "a": float(x["amount"]),
                     "e": x["entry_plan"], "d": x["checked"], "s": x["vendor_source"]})
rows.sort(key=lambda r: r["a"])
(root / "calculator" / "data.json").write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(len(rows), "rows")
