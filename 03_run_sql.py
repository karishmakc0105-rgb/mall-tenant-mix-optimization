
import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
SQL_DIR = BASE_DIR / "sql"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# Create or connect to the SQLite database
connection = sqlite3.connect(BASE_DIR / "mall_analysis.db")

# Load CSV files into database tables
files = {
    "tenants": "tenants.csv",
    "zones": "zones.csv",
    "monthly_performance": "monthly_performance.csv",
    "tenant_health_summary": "tenant_health_summary.csv"
}

for table_name, file_name in files.items():
    data = pd.read_csv(DATA_DIR / file_name)
    data.to_sql(table_name, connection, if_exists="replace", index=False)
    print(f"Loaded {table_name}: {len(data)} rows")

# Read and execute the SQL queries
sql_text = (SQL_DIR / "analysis_queries.sql").read_text(encoding="utf-8")

queries = [
    query.strip()
    for query in sql_text.split(";")
    if query.strip()
]

print("\n========== SQL ANALYSIS RESULTS ==========")

for number, query in enumerate(queries, start=1):
    result = pd.read_sql_query(query, connection)

    print(f"\n--- Query {number} ---")
    print(result.to_string(index=False))

    result.to_csv(
        OUTPUT_DIR / f"sql_result_{number}.csv",
        index=False
    )

connection.close()

print("\nSQL ANALYSIS COMPLETED")
print("Database and query results saved successfully.")
