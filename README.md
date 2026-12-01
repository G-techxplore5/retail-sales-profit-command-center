# Retail Sales & Profit Command Center
![Dashboard Overview](dashboard_overview.jpg)

An end-to-end retail data analytics project demonstrating data cleaning, querying, automation, and interactive dashboard reporting across **Excel/Power Query**, **SQL (SQLite)**, **Python (pandas)**, and **Power BI**.

## Project Structure
- `data_raw/` — Original raw sales dataset (`sales_orders_raw.xlsx`)
- `data_clean/` — Cleaned Excel and CSV outputs (`sales_orders_clean.xlsx`, `sales_orders_clean.csv`)
- `sql/` — SQLite database (`retail_analytics.db`) and category summary query (`category_summary.sql`)
- `python/` — Automation script (`analyze_sales.py`) and exported category summary (`category_summary_python.csv`)
- `retail_sales_dashboard.pbix` & `dashboard_overview.png` — Interactive Power BI dashboard and visual snapshot

## Workflow & Tools
1. **Excel & Power Query:** Standardized text casing (`Region`, `Category`), enforced data types, calculated `Net_Sales`, and validated totals via PivotTable.
2. **SQL (SQLite):** Imported cleaned orders into `retail_analytics.db` and wrote `GROUP BY` / `SUM` queries to aggregate sales by category and region.
3. **Python (`pandas`):** Automated regional and category revenue aggregations and exported `category_summary_python.csv`.
4. **Power BI:** Created a `Total Net Sales` DAX measure, built KPI and breakdown visuals, and added an interactive `Region` slicer.

## Key Findings
- **Total Net Sales:** 93,700 across 8 orders.
- **Top Region:** South led all regions at 44,550 (~48% of total net sales), followed by West (20,400), East (19,050), and North (9,700).
- **Top Category:** Electronics generated the highest revenue (51,000), ahead of Furniture (29,000) and Office Supplies (14,000).
