
import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "mall_analysis.db"
OUTPUT_PATH = BASE_DIR / "data" / "tenant_health_summary.csv"

# Check whether the database exists
if not DB_PATH.exists():
    print("Database not found. Recovery needs another approach.")
else:
    connection = sqlite3.connect(DB_PATH)

    # Check how many records are available
    count = pd.read_sql_query(
        "SELECT COUNT(*) AS total FROM tenant_health_summary",
        connection
    ).iloc[0, 0]

    print("Records available for recovery:", count)

    if count > 0:
        recovered = pd.read_sql_query(
            "SELECT * FROM tenant_health_summary",
            connection
        )

        recovered.to_csv(OUTPUT_PATH, index=False)
        print("Recovery successful!")
        print("Recovered rows:", len(recovered))
        print("Saved to:", OUTPUT_PATH)
    else:
        print("No records found in database.")

    connection.close()
