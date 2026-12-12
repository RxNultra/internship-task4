from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv("data/cleaned_retail_sales.csv")
out_dir = Path("reports/figures")
out_dir.mkdir(parents=True, exist_ok=True)

plt.rcParams["figure.figsize"] = (10, 5)
plt.rcParams["axes.titlesize"] = 12

# 1. Sales by Category
cat_sales = df.groupby("category")["sales"].sum().sort_values(ascending=True)
cat_sales.plot(kind="barh", color="#2563EB")
plt.title("1. Total Sales by Category")
plt.xlabel("Total Sales")
plt.tight_layout()
plt.savefig(out_dir / "01_sales_by_category.png", dpi=150)
plt.clf()

# 2. Profit by Category
cat_profit = df.groupby("category")["profit"].sum().sort_values(ascending=True)
colors = ["#DC2626" if v < 0 else "#16A34A" for v in cat_profit]
cat_profit.plot(kind="barh", color=colors)
plt.title("2. Total Profit by Category")
plt.xlabel("Total Profit")
plt.tight_layout()
plt.savefig(out_dir / "02_profit_by_category.png", dpi=150)
plt.clf()

# 3. Top 10 Sub-Categories by Sales
top10_sales = df.groupby("sub_category")["sales"].sum().sort_values(ascending=True).tail(10)
top10_sales.plot(kind="barh", color="#0EA5E9")
plt.title("3. Top 10 Sub-Categories by Sales")
plt.xlabel("Total Sales")
plt.tight_layout()
plt.savefig(out_dir / "03_top10_subcat_sales.png", dpi=150)
plt.clf()

# 4. Bottom 10 Sub-Categories by Profit
bot10_profit = df.groupby("sub_category")["profit"].sum().sort_values(ascending=True).head(10)
colors_sub = ["#DC2626" if v < 0 else "#16A34A" for v in bot10_profit]
bot10_profit.plot(kind="barh", color=colors_sub)
plt.title("4. Bottom 10 Sub-Categories by Profit (Loss Leaders)")
plt.xlabel("Total Profit")
plt.tight_layout()
plt.savefig(out_dir / "04_bottom10_subcat_profit.png", dpi=150)
plt.clf()

# 5. Sales vs. Profit Scatter Plot by Category
for cat, grp in df.groupby("category"):
    plt.scatter(grp["sales"], grp["profit"], label=cat, alpha=0.5, s=18)
plt.axhline(0, color="black", linestyle="--", linewidth=1)
plt.title("5. Sales vs. Profit by Category")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.legend()
plt.tight_layout()
plt.savefig(out_dir / "05_sales_vs_profit_scatter.png", dpi=150)
plt.clf()

# 6. Average Profit Margin by Discount Tier
tier_order = ["No Discount (0%)", "Low (1-20%)", "Medium (21-40%)", "High (>40%)"]
disc_margin = (
    df.groupby("discount_tier", observed=False)["profit_margin"]
    .mean()
    .reindex(tier_order)
)
disc_margin.plot(kind="bar", color="#7C3AED")
plt.axhline(0, color="black", linewidth=1)
plt.title("6. Average Profit Margin by Discount Tier")
plt.ylabel("Avg Profit Margin")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(out_dir / "06_margin_by_discount_tier.png", dpi=150)
plt.clf()

# 7. Total Sales by Discount Tier
disc_sales = df.groupby("discount_tier", observed=False)["sales"].sum().reindex(tier_order)
disc_sales.plot(kind="bar", color="#D97706")
plt.title("7. Total Sales by Discount Tier")
plt.ylabel("Total Sales")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(out_dir / "07_sales_by_discount_tier.png", dpi=150)
plt.clf()

# 8. Sales & Profit by Region
reg_summary = df.groupby("region")[["sales", "profit"]].sum().sort_values("sales", ascending=False)
reg_summary.plot(kind="bar")
plt.title("8. Sales vs. Profit by Region")
plt.ylabel("Amount")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(out_dir / "08_sales_profit_by_region.png", dpi=150)
plt.clf()

# 9. Sales & Profit by Customer Segment
seg_summary = df.groupby("segment")[["sales", "profit"]].sum().sort_values("sales", ascending=False)
seg_summary.plot(kind="bar", color=["#1D4ED8", "#10B981"])
plt.title("9. Sales vs. Profit by Segment")
plt.ylabel("Amount")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(out_dir / "09_sales_profit_by_segment.png", dpi=150)
plt.clf()

# 10. Sales & Profit by Ship Mode
ship_summary = df.groupby("ship_mode")[["sales", "profit"]].sum().sort_values("sales", ascending=False)
ship_summary.plot(kind="bar", color=["#0284C7", "#F59E0B"])
plt.title("10. Sales vs. Profit by Ship Mode")
plt.ylabel("Amount")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(out_dir / "10_sales_profit_by_ship_mode.png", dpi=150)
plt.clf()

# 11. Top 10 States by Sales
top10_states = df.groupby("state")["sales"].sum().sort_values(ascending=True).tail(10)
top10_states.plot(kind="barh", color="#059669")
plt.title("11. Top 10 States by Sales")
plt.xlabel("Total Sales")
plt.tight_layout()
plt.savefig(out_dir / "11_top10_states_sales.png", dpi=150)
plt.clf()

# 12. Top 10 Cities by Sales
top10_cities = df.groupby("city")["sales"].sum().sort_values(ascending=True).tail(10)
top10_cities.plot(kind="barh", color="#4F46E5")
plt.title("12. Top 10 Cities by Sales")
plt.xlabel("Total Sales")
plt.tight_layout()
plt.savefig(out_dir / "12_top10_cities_sales.png", dpi=150)
plt.clf()

# 13. Loss-Making vs. Profitable Line Items Count by Category
loss_counts = df.groupby(["category", "is_loss_making"]).size().unstack(fill_value=0)
loss_counts.rename(columns={0: "Profitable", 1: "Loss-Making"}).plot(
    kind="bar", color=["#16A34A", "#DC2626"]
)
plt.title("13. Profitable vs. Loss-Making Items by Category")
plt.ylabel("Number of Line Items")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(out_dir / "13_loss_items_by_category.png", dpi=150)
plt.clf()

# 14. Quantity Distribution
df["quantity"].value_counts().sort_index().plot(kind="bar", color="#6366F1")
plt.title("14. Order Quantity Distribution")
plt.xlabel("Quantity")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(out_dir / "14_quantity_distribution.png", dpi=150)
plt.clf()

# 15. Sales Boxplot by Category (Outlier View)
df.boxplot(column="sales", by="category")
plt.title("15. Sales Distribution & Outliers by Category")
plt.suptitle("")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(out_dir / "15_sales_boxplot_category.png", dpi=150)
plt.clf()

# 16. Correlation Heatmap of Numeric Features
num_df = df[["sales", "quantity", "discount", "profit", "profit_margin", "unit_price", "is_loss_making"]]
corr = num_df.corr()
plt.figure(figsize=(8, 6))
plt.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar(label="Correlation")
plt.xticks(range(len(corr.columns)), corr.columns, rotation=30, ha="right")
plt.yticks(range(len(corr.columns)), corr.columns)
for i in range(len(corr.columns)):
    for j in range(len(corr.columns)):
        plt.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", color="black", fontsize=8)
plt.title("16. Numeric Correlation Matrix")
plt.tight_layout()
plt.savefig(out_dir / "16_correlation_heatmap.png", dpi=150)
plt.clf()

print("Saved 16 charts to:", out_dir)