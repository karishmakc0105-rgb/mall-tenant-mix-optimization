# Power BI Dashboard Assembly Guide

## 1. Star Schema Data Model
1. Open **Power BI Desktop** -> **Get Data -> Text/CSV** and import `data/zones.csv`, `data/tenants.csv`, and `data/monthly_performance.csv`.
2. Go to **Modeling -> New Table** and paste the `Calendar` DAX formula from `DAX_Measures.dax`.
3. In **Model View**, verify three active one-to-many (`1 -> *`) relationships:
   - `zones[zone_id]` -> `tenants[zone_id]`
   - `tenants[tenant_id]` -> `monthly_performance[tenant_id]`
   - `Calendar[Date]` -> `monthly_performance[report_month]`

## 2. Page 1: Asset & Leasing Performance
- **Top Row (4 KPI Cards):** `Total Rental Yield`, `Sales Per SqFt`, `Rent to Sales Ratio`, `Footfall Capture Rate`.
- **Top Slicers:** Horizontal tile slicers for `zones[floor_level]` and `tenants[category]`.
- **Middle Left (Scatter Chart):** X-Axis = `Footfall Capture Rate`, Y-Axis = `Sales Per SqFt`, Legend = `tenants[category]`, Size = `tenants[leased_sqft]`.
- **Middle Right (Clustered Column Chart):** X-Axis = `zones[zone_name]`, Y-Axis = `Total Rental Yield` and `Total Gross Sales`.
- **Bottom (Matrix Visual):** Rows = `zones[floor_level]` > `tenants[category]`; Values = `Sales Per SqFt`, `Avg Dwell Time (Mins)`, `Rent to Sales Ratio`.

## 3. Page 2: Lease Optimization & Action Tracker
- **Left (Table Visual):** Filtered to `lease_end_date` within the next 180 days, displaying `tenant_name`, `category`, `zone_name`, `lease_end_date`, `leased_sqft`, and `Total Rental Yield`.
- **Right (What-If Scenario Gauge):** Insert a Numeric Range Parameter (`Reallocation Uplift %` from `0` to `0.20`) and bind `Projected Portfolio Yield` to a KPI Gauge visual.
