-- QUERY 1: Tenant Health Matrix (Sales/Sq. Ft. & Rent-to-Sales Ratio)
WITH tenant_annuals AS (
    SELECT 
        t.tenant_id,
        t.tenant_name,
        t.category,
        z.floor_level,
        z.zone_name,
        t.leased_sqft,
        t.lease_end_date,
        SUM(t.leased_sqft * t.base_rent_per_sqft) AS annual_base_rent,
        SUM(p.gross_sales_inr * t.rev_share_pct) AS annual_rev_share,
        SUM(p.gross_sales_inr) AS annual_sales,
        ROUND(AVG(p.avg_dwell_mins), 1) AS avg_dwell_mins,
        ROUND((SUM(p.store_entries)::DECIMAL / NULLIF(SUM(p.zone_footfall), 0)) * 100, 2) AS footfall_capture_pct
    FROM tenants t
    JOIN zones z ON t.zone_id = z.zone_id
    JOIN monthly_performance p ON t.tenant_id = p.tenant_id
    GROUP BY 1, 2, 3, 4, 5, 6, 7
)
SELECT 
    tenant_id,
    tenant_name,
    category,
    floor_level,
    zone_name,
    leased_sqft,
    lease_end_date,
    ROUND(annual_sales, 2) AS annual_sales,
    ROUND(annual_base_rent + annual_rev_share, 2) AS current_annual_yield,
    ROUND(annual_sales / leased_sqft, 2) AS sales_per_sqft,
    ROUND((annual_base_rent + annual_rev_share) / leased_sqft, 2) AS total_yield_per_sqft,
    ROUND(((annual_base_rent + annual_rev_share) / NULLIF(annual_sales, 0)) * 100, 2) AS rent_to_sales_pct,
    footfall_capture_pct,
    avg_dwell_mins,
    CASE 
        WHEN ((annual_base_rent + annual_rev_share) / NULLIF(annual_sales, 0)) > 0.18 THEN 'High Churn Risk'
        WHEN ((annual_base_rent + annual_rev_share) / NULLIF(annual_sales, 0)) < 0.06 THEN 'Under-Monetized'
        ELSE 'Optimal'
    END AS lease_health_status
FROM tenant_annuals
ORDER BY total_yield_per_sqft DESC;

-- QUERY 2: Zone Footfall Capture & Dead-Zone Detection
SELECT 
    z.floor_level,
    z.zone_name,
    t.category,
    COUNT(DISTINCT t.tenant_id) AS store_count,
    ROUND(AVG(p.zone_footfall), 0) AS avg_monthly_zone_footfall,
    ROUND(AVG(p.store_entries), 0) AS avg_store_entries,
    ROUND((SUM(p.store_entries)::DECIMAL / NULLIF(SUM(p.zone_footfall), 0)) * 100, 2) AS footfall_capture_pct,
    ROUND(AVG(p.avg_dwell_mins), 1) AS avg_dwell_mins,
    ROUND(SUM(p.gross_sales_inr) / SUM(t.leased_sqft), 2) AS monthly_sales_per_sqft
FROM monthly_performance p
JOIN tenants t ON p.tenant_id = t.tenant_id
JOIN zones z ON t.zone_id = z.zone_id
GROUP BY 1, 2, 3
ORDER BY z.floor_level, footfall_capture_pct ASC;

-- QUERY 3: 6-Month Lease Renewal Pipeline & Yield at Risk
SELECT 
    t.tenant_id,
    t.tenant_name,
    t.category,
    z.zone_name,
    t.lease_end_date,
    t.leased_sqft,
    ROUND(AVG((t.leased_sqft * t.base_rent_per_sqft) + (p.gross_sales_inr * t.rev_share_pct)), 2) AS avg_monthly_yield,
    ROUND(SUM(p.gross_sales_inr) / t.leased_sqft, 2) AS annual_sales_per_sqft,
    RANK() OVER (PARTITION BY z.zone_id ORDER BY SUM(p.gross_sales_inr) / t.leased_sqft ASC) AS zone_underperformance_rank
FROM tenants t
JOIN zones z ON t.zone_id = z.zone_id
JOIN monthly_performance p ON t.tenant_id = p.tenant_id
WHERE t.lease_end_date <= CURRENT_DATE + INTERVAL '180 days'
GROUP BY 1, 2, 3, 4, 5, 6
ORDER BY zone_underperformance_rank ASC, avg_monthly_yield DESC;
