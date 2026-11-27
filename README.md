# Kenapa Penjualan Toko Online Ini Naik-Turun?

Analisis 2.500 order toko online, Jan 2024 - Des 2025.
Tools: Spreadsheet, MySQL, Python, Tableau.

## Temuan Utama

1.  **Diskon menaikkan order, tapi menurunkan profit per order.**
    - With Discount: 450 order, avg profit Rp 203.974
    - Without Discount: 1.952 order, avg profit Rp 302.104
    - Artinya diskon bikin ramai, tapi tiap order jadi kurang cuan Rp 98.130.

2.  **Revenue naik-turun setiap bulan.**
    - Tertinggi: Nov 2024
    - Terendah: Jul 2024

3.  **Data bersih:**
    - Total order awal: 2.500
    - Return: 98 order (dibuang dari analisis)
    - Order bersih yang dianalisis: 2.402 order

## Validasi

Angka yang sama dibuktikan dengan 3 alat berbeda:
- Spreadsheet: Pivot + Calculated Field
- MySQL: GROUP BY + AVG
- Python: csv + collections (tanpa pandas/numpy, karena DLL numpy diblokir Windows, jadi dibuat visualisasi SVG murni)

## Dashboard Tableau

Lihat dashboard interaktif di sini:
https://public.tableau.com:9443/views/KenapaPenjualanTokoOnlineIniNaik-Turun2_402orderbersihtanpareturnJan2024-Des2025Diskonmenaikkanordertapimenurunkanrata-rataprofitdariRp302_104jadiRp203_974/EfekDiskonkeProfit?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link

## File di Repo Ini

- `Project-Ecommerce-Orders.csv` - Dataset
- `analisis.py` - Kode Python untuk analisis diskon
- `grafik_html.py` - Kode Python untuk grafik bulanan (tanpa matplotlib)
- `grafik_revenue_bulanan.html` - Hasil grafik
- `query_mysql.sql` - Query MySQL
