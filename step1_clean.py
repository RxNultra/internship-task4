import numpy as np
import pandas as pd

df = pd.read_csv("data/SampleSuperstore.csv", encoding="latin1")
print("Raw columns:", list(df.columns))

df.columns = [
    c.strip().lower().replace(" ", "_").replace("-", "_").replace(".", "_")
    for c in df.columns
]
df = df.drop_duplicates()

# Date column auto-detect
date_candidates = [c for c in df.columns if "date" in c]
for col in date_candidates:
    df[col] = pd.to_datetime(df[col], errors="coerce")

# Numeric columns auto-convert
for col in df.columns:
    if any(k in col for k in ["sales", "profit", "quantity", "discount", "revenue", "cost"]):
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Missing values handle karein
num_cols = df.select_dtypes(include=[np.number]).columns
cat_cols = df.select_dtypes(exclude=[np.number, "datetime64[ns]"]).columns

for col in num_cols:
    if df[col].isna().sum() > 0:
        df[col] = df[col].fillna(df[col].median())

for col in cat_cols:
    if df[col].isna().sum() > 0:
        df[col] = df[col].fillna("Unknown")

# Required columns check karke dropna karein
sales_col = next((c for c in ["sales", "revenue"] if c in df.columns), None)
profit_col = next((c for c in ["profit"] if c in df.columns), None)
order_date_col = next((c for c in ["order_date"] + date_candidates if c in df.columns), None)

req_cols = [c for c in [order_date_col, sales_col, profit_col] if c is not None]
if req_cols:
    df = df.dropna(subset=req_cols)

# Outlier flags (IQR)
for col in [c for c in [sales_col, profit_col] if c is not None]:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1
    if iqr != 0:
        lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        df[f"{col}_is_outlier"] = ((df[col] < lower) | (df[col] > upper)).astype(int)

# Feature engineering
if order_date_col:
    df["order_year"] = df[order_date_col].dt.year
    df["order_month"] = df[order_date_col].dt.month
    df["order_year_month"] = df[order_date_col].dt.to_period("M").astype(str)

if sales_col and profit_col:
    df["profit_margin"] = np.where(df[sales_col] != 0, df[profit_col] / df[sales_col], 0.0)
    df["is_loss_making"] = (df[profit_col] < 0).astype(int)

if sales_col and "quantity" in df.columns:
    df["unit_price"] = np.where(df["quantity"] > 0, df[sales_col] / df["quantity"], df[sales_col])

ship_col = next((c for c in date_candidates if c != order_date_col), None)
if order_date_col and ship_col:
    df["shipping_days"] = (df[ship_col] - df[order_date_col]).dt.days.clip(lower=0)

if "discount" in df.columns:
    df["discount_tier"] = pd.cut(
        df["discount"],
        bins=[-0.001, 0.0, 0.20, 0.40, 1.0],
        labels=["No Discount (0%)", "Low (1-20%)", "Medium (21-40%)", "High (>40%)"],
    )

df.to_csv("data/cleaned_retail_sales.csv", index=False)

print("Cleaned shape:", df.shape)
print("Final columns:", list(df.columns))