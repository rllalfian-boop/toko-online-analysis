import csv
from collections import defaultdict
import matplotlib.pyplot as plt

with open("Downloads/Project-Ecommerce-Orders.csv", newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

bersih = [r for r in rows if r["is_return"] == "0"]

bulanan = defaultdict(int)
for r in bersih:
    bulan = r["order_date"][:7]
    bulanan[bulan] += int(r["total_revenue"])

bulan_sorted = sorted(bulanan)
revenue = [bulanan[b] for b in bulan_sorted]

plt.figure(figsize=(12, 5))
plt.plot(bulan_sorted, revenue, marker='o')
plt.title("Revenue Bulanan - Order Bersih (Tanpa Return)")
plt.xlabel("Bulan")
plt.ylabel("Revenue (Rp)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("Downloads/grafik_revenue_bulanan.png")
print("Grafik tersimpan sebagai grafik_revenue_bulanan.png")
plt.show()