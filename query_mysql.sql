-- Total order bersih
SELECT COUNT(*) FROM orders WHERE is_return = 0;

-- Diskon vs Profit
SELECT
  CASE WHEN discount_pct > 0 THEN 'With Discount' ELSE 'Without Discount' END AS status_diskon,
  COUNT(*) AS jumlah_order,
  AVG(profit) AS avg_profit
FROM orders
WHERE is_return = 0
GROUP BY status_diskon;

-- Revenue per bulan
SELECT DATE_FORMAT(order_date, '%Y-%m') AS bulan, SUM(total_revenue) AS revenue
FROM orders
WHERE is_return = 0
GROUP BY bulan
ORDER BY bulan;