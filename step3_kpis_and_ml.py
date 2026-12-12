from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

df = pd.read_csv("data/cleaned_retail_sales.csv")

# --- PART 3: CORE KPIs ---
total_revenue = df["sales"].sum()
total_profit = df["profit"].sum()
total_records = len(df)
avg_value = df["sales"].mean()
profit_margin_pct = (total_profit / total_revenue * 100) if total_revenue else 0.0
loss_items = int(df["is_loss_making"].sum()) if "is_loss_making" in df.columns else int((df["profit"] < 0).sum())
loss_rate_pct = (loss_items / total_records * 100) if total_records else 0.0
unique_regions = df["region"].nunique() if "region" in df.columns else 0
unique_states = df["state"].nunique() if "state" in df.columns else 0

print("=== CORE KPIs ===")
print(f"Total Revenue: {total_revenue:,.2f}")
print(f"Total Profit: {total_profit:,.2f}")
print(f"Total Records / Line Items: {total_records:,}")
print(f"Average Sale per Record: {avg_value:,.2f}")
print(f"Overall Profit Margin %: {profit_margin_pct:.2f}%")
print(f"Loss-Making Items: {loss_items:,} ({loss_rate_pct:.2f}%)")
print(f"Regions: {unique_regions} | States: {unique_states}")

print("\n=== BY CATEGORY ===")
print(df.groupby("category")[["sales", "profit", "quantity", "discount"]].agg({"sales": "sum", "profit": "sum", "quantity": "sum", "discount": "mean"}))

print("\n=== BY DISCOUNT TIER ===")
print(df.groupby("discount_tier", observed=False)[["sales", "profit", "profit_margin"]].agg({"sales": "sum", "profit": "sum", "profit_margin": "mean"}))

print("\n=== BY REGION ===")
print(df.groupby("region")[["sales", "profit", "profit_margin"]].agg({"sales": "sum", "profit": "sum", "profit_margin": "mean"}))

print("\n=== BY SEGMENT ===")
print(df.groupby("segment")[["sales", "profit", "profit_margin"]].agg({"sales": "sum", "profit": "sum", "profit_margin": "mean"}))

print("\n=== BOTTOM 5 SUB-CATEGORIES BY PROFIT ===")
print(df.groupby("sub_category")[["sales", "profit"]].sum().sort_values("profit").head(5))

print("\n=== TOP 5 SUB-CATEGORIES BY PROFIT ===")
print(df.groupby("sub_category")[["sales", "profit"]].sum().sort_values("profit", ascending=False).head(5))

# --- BONUS: ML MODEL (Predicting Profit) ---
feature_cols = [
    c for c in ["ship_mode", "segment", "region", "state", "category", "sub_category", "quantity", "discount", "unit_price"]
    if c in df.columns
]
X = df[feature_cols].copy()
y = df["profit"].copy()

cat_cols = X.select_dtypes(exclude=[np.number]).columns.tolist()
num_cols = X.select_dtypes(include=[np.number]).columns.tolist()

preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
        ("num", "passthrough", num_cols),
    ]
)

model = Pipeline(
    steps=[
        ("prep", preprocessor),
        ("rf", RandomForestRegressor(n_estimators=150, random_state=42, n_jobs=-1)),
    ]
)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model.fit(X_train, y_train)
preds = model.predict(X_test)

mae = mean_absolute_error(y_test, preds)
r2 = r2_score(y_test, preds)

print("\n=== BONUS ML MODEL (Random Forest Profit Predictor) ===")
print(f"Test MAE: {mae:.2f}")
print(f"Test R2:  {r2:.4f}")

pred_out = X_test.copy()
pred_out["actual_profit"] = y_test.values
pred_out["predicted_profit"] = np.round(preds, 2)
pred_out["profit_error"] = np.round(pred_out["actual_profit"] - pred_out["predicted_profit"], 2)
pred_out.to_csv("data/ml_profit_predictions.csv", index=False)
print("Saved predictions to: data/ml_profit_predictions.csv")