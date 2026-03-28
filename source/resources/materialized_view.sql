CREATE MATERIALIZED VIEW gold.sales_summary_mv AS
SELECT
    TO_CHAR(invoice_date, 'YYYY-MM') AS periode,
    CASE
        WHEN price BETWEEN 100000000 AND 250000000 THEN 'LOW'
        WHEN price > 250000000 AND price <= 400000000 THEN 'MEDIUM'
        WHEN price > 400000000 THEN 'HIGH'
        ELSE 'UNKNOWN'
    END AS class,
    model,
    SUM(price) AS total
FROM silver.sales
GROUP BY 1, 2, 3
ORDER BY 1, 2, 3;


CREATE MATERIALIZED VIEW gold.after_sales_summary_mv AS
SELECT
    TO_CHAR(service_date, 'YYYY') AS periode,
    s.vin,
    c.name AS customer_name,
    ca.address,
    COUNT(a.service_ticket) AS count_service,
    CASE
        WHEN COUNT(a.service_ticket) < 5 THEN 'LOW'
        WHEN COUNT(a.service_ticket) BETWEEN 5 AND 10 THEN 'MEDIUM'
        WHEN COUNT(a.service_ticket) > 10 THEN 'HIGH'
    END AS priority
FROM silver.after_sales a
JOIN silver.sales s ON a.vin = s.vin
JOIN silver.customers c ON s.customer_id = c.id
LEFT JOIN silver.customers_address ca ON c.id = ca.customer_id
GROUP BY 1,2,3,4
ORDER BY 1,3,2;


CREATE MATERIALIZED VIEW gold.customer_sales_after_sales_mv AS
SELECT
    TO_CHAR(s.invoice_date, 'YYYY-MM') AS sales_periode,
        CASE
        WHEN s.price BETWEEN 100000000 AND 250000000 THEN 'LOW'
        WHEN s.price > 250000000 AND s.price <= 400000000 THEN 'MEDIUM'
        WHEN s.price > 400000000 THEN 'HIGH'
        ELSE 'UNKNOWN'
    END AS sales_class,
    s.model,
    s.vin,
    c.id AS customer_id,
    c.name AS customer_name,
    ca.address,
    ca.city,
    ca.province,
       TO_CHAR(a.service_date, 'YYYY') AS service_periode,
    COUNT(a.service_ticket) AS count_service,
    CASE
        WHEN COUNT(a.service_ticket) < 5 THEN 'LOW'
        WHEN COUNT(a.service_ticket) BETWEEN 5 AND 10 THEN 'MEDIUM'
        WHEN COUNT(a.service_ticket) > 10 THEN 'HIGH'
    END AS service_priority
FROM silver.sales s
JOIN silver.customers c ON s.customer_id = c.id
LEFT JOIN silver.customers_address ca ON c.id = ca.customer_id
LEFT JOIN silver.after_sales a ON s.vin = a.vin
GROUP BY
    s.vin, s.invoice_date, s.model, s.price, c.id, c.name,
    ca.address, ca.city, ca.province, a.service_date
ORDER BY s.invoice_date, c.id, s.vin;

