
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# File locations
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load datasets
tenants = pd.read_csv(DATA_DIR / "tenants.csv")
monthly = pd.read_csv(DATA_DIR / "monthly_performance.csv")

# Convert date
monthly["report_month"] = pd.to_datetime(monthly["report_month"])

# Merge tenant details with monthly performance
df = monthly.merge(
    tenants,
    on="tenant_id",
    how="left"
)

# ----------------------------------
# 1. OVERALL BUSINESS PERFORMANCE
# ----------------------------------

total_sales = df["gross_sales_inr"].sum()
total_tenants = tenants["tenant_id"].nunique()
total_records = len(df)
total_area = tenants["leased_sqft"].sum()

print("\n========== OVERALL PERFORMANCE ==========")
print("Total Tenants:", total_tenants)
print("Monthly Records:", total_records)
print("Total Gross Sales: Rs.", round(total_sales, 2))
print("Total Leased Area:", total_area, "sq.ft.")

# ----------------------------------
# 2. CATEGORY-WISE PERFORMANCE
# ----------------------------------

category_sales = (
    df.groupby("category")["gross_sales_inr"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== CATEGORY PERFORMANCE ==========")
print(category_sales)

category_sales.to_csv(
    OUTPUT_DIR / "category_performance.csv"
)

# Category revenue chart
category_sales.plot(
    kind="bar",
    figsize=(9, 5),
    title="Revenue by Tenant Category"
)

plt.ylabel("Gross Sales (INR)")
plt.xlabel("Tenant Category")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "category_revenue.png")
plt.close()

# ----------------------------------
# 3. TOP 10 TENANTS
# ----------------------------------

tenant_sales = (
    df.groupby(["tenant_id", "tenant_name"])["gross_sales_inr"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== TOP 10 TENANTS ==========")
print(tenant_sales.head(10))

tenant_sales.head(10).to_csv(
    OUTPUT_DIR / "top_10_tenants.csv"
)

tenant_sales.head(10).sort_values().plot(
    kind="barh",
    figsize=(9, 5),
    title="Top 10 Tenants by Gross Sales"
)

plt.xlabel("Gross Sales (INR)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top_10_tenants.png")
plt.close()

# ----------------------------------
# 4. BOTTOM 10 TENANTS
# ----------------------------------

print("\n========== BOTTOM 10 TENANTS ==========")
print(tenant_sales.tail(10))

tenant_sales.tail(10).to_csv(
    OUTPUT_DIR / "bottom_10_tenants.csv"
)

# ----------------------------------
# 5. MONTHLY SALES TREND
# ----------------------------------

monthly_sales = (
    df.groupby("report_month")["gross_sales_inr"]
    .sum()
)

print("\n========== MONTHLY SALES ==========")
print(monthly_sales)

monthly_sales.to_csv(
    OUTPUT_DIR / "monthly_sales.csv"
)

monthly_sales.plot(
    kind="line",
    marker="o",
    figsize=(10, 5),
    title="Monthly Mall Sales Trend"
)

plt.xlabel("Month")
plt.ylabel("Gross Sales (INR)")
plt.grid(True)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "monthly_sales_trend.png")
plt.close()

# ----------------------------------
# 6. SALES PER SQ.FT.
# ----------------------------------

tenant_area = (
    tenants.set_index("tenant_id")["leased_sqft"]
)

tenant_efficiency = (
    tenant_sales.groupby(level="tenant_id").sum()
    if False else None
)

annual_tenant_sales = (
    df.groupby("tenant_id")["gross_sales_inr"].sum()
)

sales_per_sqft = (
    annual_tenant_sales / tenant_area
).sort_values(ascending=False)

print("\n========== SALES PER SQ.FT. ==========")
print(sales_per_sqft.head(10))

sales_per_sqft.to_csv(
    OUTPUT_DIR / "sales_per_sqft.csv"
)

# ----------------------------------
# FINAL
# ----------------------------------

print("\n========== EDA COMPLETED ==========")
print("All reports and charts saved in outputs folder.")
