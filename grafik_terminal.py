import csv
from collections import defaultdict

with open("Project-Ecommerce-Orders.csv", newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

bersih = [r for r in rows if r["is_return"] == "0"]

bulanan = defaultdict(int)
for r in bersih:
    bulan = r["order_date"][:7]
    bulanan[bulan] += int(r["total_revenue"])

bulan_sorted = sorted(bulanan)
values = [bulanan[b] for b in bulan_sorted]
max_v = max(values)
min_v = min(values)
max_bulan = max(bulanan, key=bulanan.get)
min_bulan = min(bulanan, key=bulanan.get)

print("REVENUE BULANAN - ORDER BERSIH")
print("Tertinggi: " + max_bulan + " = " + str(max_v))
print("Terendah: " + min_bulan + " = " + str(min_v))
print("")

for b in bulan_sorted:
    v = bulanan[b]
    panjang = int(v * 50 / max_v)
    bar = "#" * panjang
    print(b + " | " + bar + " " + str(v))

with open("hasil_bulanan.csv", "w", newline='', encoding='utf-8') as out:
    w = csv.writer(out)
    w.writerow(["bulan", "revenue"])
    for b in bulan_sorted:
        w.writerow([b, bulanan[b]])

print("")
print("Tersimpan sebagai hasil_bulanan.csv")