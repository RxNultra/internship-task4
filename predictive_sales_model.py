from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

BASE_DIR = Path(__file__).resolve().parent.parent
csv_path = BASE_DIR / "data" / "cleaned_superstore_data.csv"
out_path = BASE_DIR / "data" / "predicted_sales_sample.csv"

df = pd.read_csv(csv_path)

cat_cols = ["ship_mode", "segment", "region", "state", "category", "sub_category"]
num_cols = ["quantity", "discount"]

X = df[cat_cols + num_cols]
y = df["sales"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model_pipeline = Pipeline([
    ("preprocessor", ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
        ("num", "passthrough", num_cols),
    ])),
    ("regressor", RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)),
])

model_pipeline.fit(X_train, y_train)
test_preds = model_pipeline.predict(X_test)

mae = mean_absolute_error(y_test, test_preds)
r2 = r2_score(y_test, test_preds)

print(f"Test MAE: ${mae:,.2f}")
print(f"Test R2:  {r2:.4f}")

results = X_test.copy()
results["actual_sales"] = y_test.values
results["predicted_sales"] = test_preds.round(2)
results.to_csv(out_path, index=False)
print(f"Saved predictions to: {out_path}")