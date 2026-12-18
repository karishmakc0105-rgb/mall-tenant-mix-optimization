
-- 1. Total number of tenants
SELECT COUNT(DISTINCT tenant_id) AS total_tenants
FROM tenants;

-- 2. Sales by tenant category
SELECT
    t.category,
    ROUND(SUM(m.gross_sales_inr), 2) AS total_sales
FROM tenants t
JOIN monthly_performance m
    ON t.tenant_id = m.tenant_id
GROUP BY t.category
ORDER BY total_sales DESC;

-- 3. Top 10 tenants by annual sales
SELECT
    t.tenant_id,
    t.tenant_name,
    t.category,
    ROUND(SUM(m.gross_sales_inr), 2) AS annual_sales
FROM tenants t
JOIN monthly_performance m
    ON t.tenant_id = m.tenant_id
GROUP BY t.tenant_id, t.tenant_name, t.category
ORDER BY annual_sales DESC
LIMIT 10;

-- 4. Bottom 10 tenants by annual sales
SELECT
    t.tenant_id,
    t.tenant_name,
    t.category,
    ROUND(SUM(m.gross_sales_inr), 2) AS annual_sales
FROM tenants t
JOIN monthly_performance m
    ON t.tenant_id = m.tenant_id
GROUP BY t.tenant_id, t.tenant_name, t.category
ORDER BY annual_sales ASC
LIMIT 10;

-- 5. Monthly mall-wide tenant sales
SELECT
    report_month,
    ROUND(SUM(gross_sales_inr), 2) AS monthly_sales
FROM monthly_performance
GROUP BY report_month
ORDER BY report_month;

-- 6. Sales per square foot for each tenant
SELECT
    t.tenant_id,
    t.tenant_name,
    t.category,
    t.leased_sqft,
    ROUND(SUM(m.gross_sales_inr), 2) AS annual_sales,
    ROUND(SUM(m.gross_sales_inr) / t.leased_sqft, 2)
        AS sales_per_sqft
FROM tenants t
JOIN monthly_performance m
    ON t.tenant_id = m.tenant_id
WHERE t.leased_sqft > 0
GROUP BY
    t.tenant_id,
    t.tenant_name,
    t.category,
    t.leased_sqft
ORDER BY sales_per_sqft DESC;

-- 7. Tenant lease health summary
SELECT
    lease_health_status,
    COUNT(*) AS tenant_count,
    ROUND(AVG(rent_to_sales_pct), 2) AS avg_rent_to_sales_pct
FROM tenant_health_summary
GROUP BY lease_health_status
ORDER BY tenant_count DESC;
