-- Commercial Mall Footfall & Tenant Mix Optimization Schema
CREATE TABLE zones (
    zone_id VARCHAR(10) PRIMARY KEY,
    floor_level VARCHAR(20) NOT NULL,
    zone_name VARCHAR(50) NOT NULL,
    zone_tier VARCHAR(15) NOT NULL,
    total_area_sqft INT NOT NULL
);

CREATE TABLE tenants (
    tenant_id VARCHAR(10) PRIMARY KEY,
    tenant_name VARCHAR(100) NOT NULL,
    category VARCHAR(30) NOT NULL,
    zone_id VARCHAR(10) NOT NULL REFERENCES zones(zone_id),
    leased_sqft INT NOT NULL,
    base_rent_per_sqft DECIMAL(10, 2) NOT NULL,
    rev_share_pct DECIMAL(5, 2) NOT NULL,
    lease_end_date DATE NOT NULL
);

CREATE TABLE monthly_performance (
    record_id SERIAL PRIMARY KEY,
    tenant_id VARCHAR(10) NOT NULL REFERENCES tenants(tenant_id),
    report_month DATE NOT NULL,
    zone_footfall INT NOT NULL,
    store_entries INT NOT NULL,
    avg_dwell_mins DECIMAL(5, 2) NOT NULL,
    gross_sales_inr DECIMAL(12, 2) NOT NULL
);

CREATE INDEX idx_perf_tenant_month ON monthly_performance(tenant_id, report_month);
CREATE INDEX idx_tenants_zone ON tenants(zone_id);
