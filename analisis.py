import csv
from collections import defaultdict

with open("Project-Ecommerce-Orders.csv", newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

bersih = [r for r in rows if r["is_return"] == "0"]
print(f"Total order bersih: {len(bersih)}")

hasil = defaultdict(lambda: {"jumlah_order": 0, "total_revenue": 0, "total_profit": 0})
for r in bersih:
    status = "With Discount" if float(r["discount_pct"]) > 0 else "Without Discount"
    hasil[status]["jumlah_order"] += 1
    hasil[status]["total_revenue"] += int(r["total_revenue"])
    hasil[status]["total_profit"] += int(r["profit"])

for status, v in hasil.items():
    avg = v["total_profit"] // v["jumlah_order"]
    print(f"{status}: {v['jumlah_order']} order, avg profit {avg}")