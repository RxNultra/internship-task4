from pathlib import Path
import pandas as pd

df = pd.read_csv("data/cleaned_retail_sales.csv")
out_path = Path("reports/task04_summary.txt")
out_path.parent.mkdir(parents=True, exist_ok=True)

lines = []
lines.append("=== CORE KPIs ===")
lines.append(f"Total Revenue: {df['sales'].sum():,.2f}")
lines.append(f"Total Profit: {df['profit'].sum():,.2f}")
lines.append(f"Total Line Items: {len(df):,}")
lines.append(f"Average Sale Value: {df['sales'].mean():,.2f}")
lines.append(f"Profit Margin %: {(df['profit'].sum() / df['sales'].sum() * 100):.2f}%")
lines.append(f"Loss-Making Items: {int(df['is_loss_making'].sum()):,} ({(df['is_loss_making'].mean() * 100):.2f}%)")

for label, col in [
    ("CATEGORY", "category"),
    ("DISCOUNT TIER", "discount_tier"),
    ("REGION", "region"),
    ("SEGMENT", "segment"),
    ("SHIP MODE", "ship_mode"),
]:
    lines.append(f"\n=== BY {label} ===")
    grp = df.groupby(col, observed=False)[["sales", "profit", "profit_margin", "discount"]].agg(
        {"sales": "sum", "profit": "sum", "profit_margin": "mean", "discount": "mean"}
    )
    lines.append(grp.to_string())

lines.append("\n=== BOTTOM 10 SUB-CATEGORIES BY PROFIT ===")
lines.append(df.groupby("sub_category")[["sales", "profit"]].sum().sort_values("profit").head(10).to_string())

lines.append("\n=== TOP 10 SUB-CATEGORIES BY PROFIT ===")
lines.append(df.groupby("sub_category")[["sales", "profit"]].sum().sort_values("profit", ascending=False).head(10).to_string())

out_path.write_text("\n".join(lines), encoding="utf-8")
print("Saved full summary to:", out_path)
print(out_path.read_text(encoding="utf-8"))