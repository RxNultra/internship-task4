import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
csv_path = BASE_DIR / "data" / "cleaned_superstore_data.csv"

df = pd.read_csv(csv_path)

conn = sqlite3.connect(":memory:")
df.to_sql("cleaned_superstore_data", conn, index=False, if_exists="replace")

queries = {
    "1. Overall KPIs": """
        SELECT
            COUNT(*) AS total_rows,
            ROUND(SUM(sales), 2) AS total_sales,
            ROUND(SUM(profit), 2) AS total_profit,
            ROUND(SUM(profit) * 100.0 / NULLIF(SUM(sales), 0), 2) AS overall_margin_pct,
            SUM(quantity) AS total_units
        FROM cleaned_superstore_data;
    """,
    "2. Category Comparison": """
        SELECT
            category,
            ROUND(SUM(sales), 2) AS total_sales,
            ROUND(SUM(profit), 2) AS total_profit,
            ROUND(SUM(profit) * 100.0 / NULLIF(SUM(sales), 0), 2) AS margin_pct,
            SUM(quantity) AS total_units
        FROM cleaned_superstore_data
        GROUP BY category
        ORDER BY total_sales DESC;
    """,
    "3. Top 5 Sub-Categories by Sales": """
        SELECT
            sub_category,
            category,
            ROUND(SUM(sales), 2) AS total_sales,
            ROUND(SUM(profit), 2) AS total_profit,
            SUM(quantity) AS total_units
        FROM cleaned_superstore_data
        GROUP BY sub_category, category
        ORDER BY total_sales DESC
        LIMIT 5;
    """,
    "4. Regional Performance": """
        SELECT
            region,
            ROUND(SUM(sales), 2) AS total_sales,
            ROUND(SUM(profit), 2) AS total_profit,
            ROUND(SUM(profit) * 100.0 / NULLIF(SUM(sales), 0), 2) AS margin_pct,
            ROUND(AVG(discount) * 100, 1) AS avg_discount_pct
        FROM cleaned_superstore_data
        GROUP BY region
        ORDER BY total_sales DESC;
    """,
}

for title, sql in queries.items():
    print(f"\n=== {title} ===")
    print(pd.read_sql_query(sql, conn).to_string(index=False))

conn.close()