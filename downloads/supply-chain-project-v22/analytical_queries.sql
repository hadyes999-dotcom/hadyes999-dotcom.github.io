-- Project 7: Supply Chain & Delivery SLA Intelligence (SQLite)
-- DATA LABEL: SYNTHETIC / CONCEPTUAL SIMULATION (5,000 orders) — NOT a real client dataset.

-- @query: kpis
SELECT COUNT(*) AS total_orders,
       SUM(on_time) AS on_time_orders,
       COUNT(*) - SUM(on_time) AS late_orders,
       ROUND(100.0 * SUM(on_time) / NULLIF(COUNT(*), 0), 1) AS otd_pct,
       ROUND(AVG(actual_days), 2) AS avg_delivery_days,
       ROUND(SUM(order_value_usd), 2) AS total_gmv_usd,
       ROUND(SUM(CASE WHEN on_time = 0 THEN order_value_usd ELSE 0 END), 2) AS revenue_at_risk_usd,
       ROUND(AVG(shipping_cost_usd), 2) AS avg_ship_cost_usd
FROM shipments;

-- @query: by_region
SELECT region,
       COUNT(*) AS orders,
       SUM(on_time) AS on_time_orders,
       ROUND(100.0 * SUM(on_time) / NULLIF(COUNT(*), 0), 1) AS otd_pct,
       ROUND(AVG(actual_days), 2) AS avg_days,
       ROUND(SUM(CASE WHEN on_time = 0 THEN order_value_usd ELSE 0 END), 0) AS risk_usd
FROM shipments
GROUP BY region
ORDER BY orders DESC;

-- @query: by_carrier
SELECT carrier,
       COUNT(*) AS orders,
       ROUND(100.0 * SUM(on_time) / NULLIF(COUNT(*), 0), 1) AS otd_pct,
       ROUND(AVG(actual_days), 2) AS avg_days,
       ROUND(AVG(shipping_cost_usd), 2) AS avg_cost_usd
FROM shipments
GROUP BY carrier
ORDER BY otd_pct DESC;

-- @query: delay_reasons
SELECT delay_reason,
       COUNT(*) AS late_orders,
       ROUND(100.0 * COUNT(*) / NULLIF((SELECT COUNT(*) FROM shipments WHERE on_time = 0), 0), 1) AS pct_of_late
FROM shipments
WHERE on_time = 0
GROUP BY delay_reason
ORDER BY late_orders DESC;

-- @query: monthly_otd
SELECT order_month,
       COUNT(*) AS orders,
       ROUND(100.0 * SUM(on_time) / NULLIF(COUNT(*), 0), 1) AS otd_pct
FROM shipments
GROUP BY order_month
ORDER BY order_month;
