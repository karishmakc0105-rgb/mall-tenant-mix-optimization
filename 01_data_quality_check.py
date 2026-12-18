
import pandas as pd
from pathlib import Path

# Project data folder
DATA_DIR = Path(__file__).parent / "data"

# Load all datasets
tenants = pd.read_csv(DATA_DIR / "tenants.csv")
zones = pd.read_csv(DATA_DIR / "zones.csv")
monthly = pd.read_csv(DATA_DIR / "monthly_performance.csv")
health = pd.read_csv(DATA_DIR / "tenant_health_summary.csv")

# Convert date columns
tenants["lease_end_date"] = pd.to_datetime(
    tenants["lease_end_date"], errors="coerce"
)

monthly["report_month"] = pd.to_datetime(
    monthly["report_month"], errors="coerce"
)

health["lease_end_date"] = pd.to_datetime(
    health["lease_end_date"], errors="coerce"
)

# Dataset overview
datasets = {
    "Tenants": tenants,
    "Zones": zones,
    "Monthly Performance": monthly,
    "Tenant Health Summary": health
}

print("\n========== DATASET OVERVIEW ==========")

for name, df in datasets.items():
    print(f"\n{name}")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])
    print("Column names:", list(df.columns))

# Missing values
print("\n========== MISSING VALUES ==========")

for name, df in datasets.items():
    print(f"\n{name}")
    print(df.isnull().sum())

# Duplicate records
print("\n========== DUPLICATES ==========")

for name, df in datasets.items():
    print(name, ":", df.duplicated().sum())

# Unique identifiers
print("\n========== UNIQUE RECORDS ==========")

print("Unique tenants:", tenants["tenant_id"].nunique())
print("Unique zones:", zones["zone_id"].nunique())

# Check relationships
print("\n========== RELATIONSHIP CHECKS ==========")

print(
    "Invalid tenant IDs:",
    (~monthly["tenant_id"].isin(tenants["tenant_id"])).sum()
)

print(
    "Invalid zone IDs:",
    (~tenants["zone_id"].isin(zones["zone_id"])).sum()
)

print(
    "Invalid health tenant IDs:",
    (~health["tenant_id"].isin(tenants["tenant_id"])).sum()
)

# Check numerical values
print("\n========== NUMERICAL CHECKS ==========")

numeric_columns = [
    "zone_footfall",
    "store_entries",
    "avg_dwell_mins",
    "gross_sales_inr"
]

print("Negative monthly values:")
print((monthly[numeric_columns] < 0).sum())

print(
    "Entries exceeding footfall:",
    (monthly["store_entries"] > monthly["zone_footfall"]).sum()
)

# Monthly reporting period
print("\n========== REPORTING PERIOD ==========")

print("Start:", monthly["report_month"].min())
print("End:", monthly["report_month"].max())

print("\n========== VALIDATION COMPLETED ==========")
