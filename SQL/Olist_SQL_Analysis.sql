-- ============================================================================
-- OLIST BRAZILIAN E-COMMERCE - INDEPENDENT SQL ANALYSIS (SQLite)
-- Source: Approved Cleaned_Data & Master_Dataset Summaries (Read-Only Copy)
-- ============================================================================

-- 1. TOTAL ORDERS (Order Lifecycle vs Orders with Items)
SELECT
    COUNT(DISTINCT o.order_id) AS total_orders_in_orders_table,
    COUNT(DISTINCT oi.order_id) AS unique_orders_with_items,
    COUNT(DISTINCT o.order_id) - COUNT(DISTINCT oi.order_id) AS orders_without_items
FROM orders o
LEFT JOIN order_items oi ON o.order_id = oi.order_id;

-- 2. TOTAL PRODUCT SALES, FREIGHT & GROSS ORDER VALUE
SELECT
    COUNT(*) AS total_items_sold,
    ROUND(SUM(price), 2) AS total_product_sales,
    ROUND(SUM(freight_value), 2) AS total_freight_value,
    ROUND(SUM(price + freight_value), 2) AS total_order_value
FROM order_items;

-- 3. AVERAGE ORDER VALUE (AOV)
SELECT
    COUNT(DISTINCT order_id) AS unique_orders,
    ROUND(SUM(price), 2) AS total_product_sales,
    ROUND(SUM(price + freight_value), 2) AS total_order_value,
    ROUND(SUM(price) * 1.0 / COUNT(DISTINCT order_id), 2) AS avg_product_sales_per_order,
    ROUND(SUM(price + freight_value) * 1.0 / COUNT(DISTINCT order_id), 2) AS avg_order_value_incl_freight
FROM order_items;

-- 4. MONTHLY SALES TREND
SELECT
    strftime('%Y-%m', o.order_purchase_timestamp) AS purchase_month,
    COUNT(DISTINCT oi.order_id) AS unique_orders,
    COUNT(*) AS items_sold,
    ROUND(SUM(oi.price), 2) AS product_sales,
    ROUND(SUM(oi.freight_value), 2) AS freight_value,
    ROUND(SUM(oi.price + oi.freight_value), 2) AS total_order_value
FROM order_items oi
INNER JOIN orders o ON oi.order_id = o.order_id
GROUP BY strftime('%Y-%m', o.order_purchase_timestamp)
ORDER BY purchase_month ASC;

-- 5. TOP 10 PRODUCT CATEGORIES BY PRODUCT SALES
SELECT
    CASE
        WHEN p.product_category_name = 'Unknown' THEN 'Unknown'
        ELSE COALESCE(ct.product_category_name_english, p.product_category_name)
    END AS product_category,
    COUNT(*) AS items_sold,
    ROUND(SUM(oi.price), 2) AS product_sales,
    ROUND(SUM(oi.price + oi.freight_value), 2) AS total_order_value,
    ROUND(AVG(oi.price), 2) AS avg_item_price
FROM order_items oi
INNER JOIN products p ON oi.product_id = p.product_id
LEFT JOIN category_translation ct ON p.product_category_name = ct.product_category_name
GROUP BY product_category
ORDER BY product_sales DESC
LIMIT 10;

-- 6. ORDER STATUS DISTRIBUTION
SELECT
    order_status,
    COUNT(*) AS order_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM orders), 2) AS share_pct
FROM orders
GROUP BY order_status
ORDER BY order_count DESC;
