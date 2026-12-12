# Devixo Solutions — Task 04: Retail Sales Analytics
## Insights & Actionable Recommendations

### Executive Summary
- **Dataset:** `data/SampleSuperstore.csv` processed into `data/cleaned_retail_sales.csv` (`9,977` cleaned rows) with `data/ml_profit_predictions.csv` and `16` EDA charts.
- **Core KPIs:** Total Revenue `2.30M`, Total Profit `286.24K`, Profit Margin % `12.47%`, and Loss Rate % `18.73%`.
- **ML Model Performance:** `RandomForestRegressor` profit predictor achieved `Test MAE: 22.53` and `Test R²: 0.6041`.
- **Dashboard Deliverable:** Built and saved in `dashboard/task04_retail_analytics.pbix`.

---

### 15 Data-Backed Insights

1. **Overall Revenue & Profit Baseline:** Across `9,977` cleaned records in `cleaned_retail_sales.csv`, total revenue stands at `2.30M` and total profit at `286.24K`, yielding an overall profit margin of `12.47%`.
2. **Notable Loss-Making Order Rate:** `18.73%` of line items are loss-making (`is_loss_making = 1`), meaning nearly one in five records erodes profit despite positive top-line sales.
3. **Top Profit Sub-Categories:** `Accessories` (`41,936.64` profit), `Paper` (`33,944.24` profit), `Binders` (`30,228.00` profit), `Chairs` (`26,567.13` profit), and `Storage` (`21,278.83` profit) lead profit generation.
4. **High-Efficiency Sub-Categories:** `Paper` (`78,224.14` sales generating `33,944.24` profit) and `Envelopes` (`16,476.40` sales generating `6,964.18` profit) convert sales into profit efficiently.
5. **High-Revenue Furniture Items:** `Chairs` (`327,777.76` sales) and `Storage` (`223,843.61` sales) drive major sales volume, but margin concentration is lower than top profit leaders.
6. **Standard Class Volume Dominance:** `Standard Class` accounts for the highest volume at `1,357,316` (`1.357316e+06`) sales and `163,969.23` profit, with an average profit margin of `10.96%` (`0.109558`).
7. **Second Class Margin Advantage:** `Second Class` records `459,177` sales and `57,446.65` profit while delivering a `15.10%` (`0.151017`) average profit margin.
8. **Same Day & First Class Margins:** `Same Day` (`128,321.70` sales, `15,871.89` profit) averages a `13.75%` (`0.137521`) profit margin, while `First Class` (`351,380.50` sales, `48,953.66` profit) averages `11.58%` (`0.115804`).
9. **Discount Exposure Across Ship Modes:** Average discounts across shipping modes range from `13.86%` (`Second Class`) to `16.46%` (`First Class`), with `Standard Class` averaging `16.02%`.
10. **Discount Tier Margin Compression:** Across `discount_tier` (`No Discount (0%)`, `Low (1-20%)`, `Medium (21-40%)`, `High (>40%)`) and `06_margin_by_discount_tier.png`, steeper discounting pressures margins downward.
11. **Regional Performance Spread:** `West`, `East`, `Central`, and `South` show clear differences in sales and profit contributions across the retail network.
12. **Category & Segment Patterns:** `02_profit_by_category.png` and `09_sales_profit_by_segment.png` highlight distinct profitability profiles across categories and customer segments.
13. **Geographic Concentration:** Top 10 states and top 10 cities (`11_top10_states_sales.png`, `12_top10_cities_sales.png`) account for a major share of overall sales activity.
14. **Outliers & Correlation Signals:** `sales_is_outlier`, `profit_is_outlier`, and `16_correlation_heatmap.png` capture extreme orders and feature correlations worth monitoring.
15. **Predictive Model Reliability:** `RandomForestRegressor` (`data/ml_profit_predictions.csv`) achieved `Test MAE: 22.53` and `Test R²: 0.6041`, explaining `60.41%` of profit variance on test data.

---

### 10 Actionable Recommendations

1. **Cap Heavy Discount Tiers:** Restrict `Medium (21-40%)` and `High (>40%)` discounts on low-margin items to curb the `18.73%` loss rate.
2. **Scale Accessories & Paper:** Promote high-profit `Accessories` (`41,936.64`) and `Paper` (`33,944.24`) through bundles, repeat-order prompts, and featured placement.
3. **Protect Chairs & Storage Profitability:** Review pricing, discounting, and fulfillment costs on `Chairs` (`327,777.76` sales) and `Storage` (`223,843.61` sales).
4. **Promote Second Class Where Fit:** Test `Second Class` (`15.10%` average profit margin) as a cost-effective option on eligible orders.
5. **Audit Standard Class Loss Drivers:** Inspect loss-making orders inside `Standard Class` (`1,357,316` sales, `16.02%` average discount) to tighten promo rules.
6. **Use ML Scores for Pre-Order Screening:** Flag orders with low predicted profit from `RandomForestRegressor` (`Test R²: 0.6041`, `Test MAE: 22.53`) before applying extra discounts.
7. **Review High-Error ML Predictions:** Examine rows in `ml_profit_predictions.csv` where `actual_profit` and `predicted_profit` diverge most to refine features.
8. **Prioritize Top 10 States & Cities:** Maintain strong inventory availability and fulfillment SLA in top-selling states and cities.
9. **Rework Bottom Sub-Categories:** Adjust pricing, pack sizes, or catalog focus for underperforming items shown in `04_bottom10_subcat_profit.png`.
10. **Run Weekly Power BI Reviews:** Use `dashboard/task04_retail_analytics.pbix` slicers (`region`, `category`, `discount_tier`) to track `12.47%` profit margin and `18.73%` loss rate every week.