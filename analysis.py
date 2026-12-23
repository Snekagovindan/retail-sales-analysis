"""
Retail Sales Analysis — Sneka G portfolio project.
Generates a realistic sample retail dataset, cleans it, analyses it with
Python (Pandas) and SQL (SQLite), and saves charts + a summary report.
Run: python3 analysis.py
"""
import sqlite3
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = Path(__file__).parent
DATA, OUT, SQL = BASE / "data", BASE / "output", BASE / "sql"
for d in (DATA, OUT, SQL):
    d.mkdir(exist_ok=True)

rng = np.random.default_rng(42)

# ---------- 1. Create sample dataset (clearly labelled sample data) ----------
n = 3000
dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")
categories = {
    "Electronics": (["Headphones", "Smart Watch", "Bluetooth Speaker", "Laptop Stand"], 800, 3500),
    "Groceries": (["Rice 5kg", "Cooking Oil 1L", "Coffee 500g", "Snacks Pack"], 80, 700),
    "Clothing": (["T-Shirt", "Jeans", "Kurti", "Sneakers"], 400, 3000),
    "Home & Kitchen": (["Mixer Grinder", "Dinner Set", "Water Bottle", "LED Lamp"], 300, 4500),
    "Beauty": (["Face Wash", "Moisturiser", "Lipstick", "Hair Oil"], 120, 1200),
}
cats = rng.choice(list(categories), n, p=[0.24, 0.30, 0.20, 0.14, 0.12])
products, prices = [], []
for c in cats:
    items, lo, hi = categories[c]
    products.append(rng.choice(items))
    prices.append(round(float(rng.uniform(lo, hi)), 2))

df = pd.DataFrame({
    "order_id": [f"ORD{10001+i}" for i in range(n)],
    "order_date": dates,
    "customer_id": [f"CUST{rng.integers(1, 2201):04d}" for _ in range(n)],
    "city": rng.choice(["Chennai", "Bengaluru", "Salem", "Coimbatore", "Hyderabad", "Mumbai"], n,
                        p=[0.26, 0.24, 0.14, 0.12, 0.14, 0.10]),
    "category": cats,
    "product": products,
    "quantity": rng.choice([1,2,3,4,5], n, p=[0.55,0.25,0.12,0.05,0.03]),
    "unit_price": prices,
    "discount_pct": rng.choice([0, 5, 10, 15, 20], n, p=[0.45, 0.20, 0.18, 0.10, 0.07]),
    "payment_method": rng.choice(["UPI", "Card", "Cash", "Net Banking"], n, p=[0.48, 0.27, 0.15, 0.10]),
    "returned": rng.choice([0, 1], n, p=[0.94, 0.06]),
})
# introduce a few missing values + duplicates to demonstrate cleaning
df.loc[rng.choice(n, 25, replace=False), "city"] = np.nan
df = pd.concat([df, df.sample(15, random_state=1)], ignore_index=True)
df.to_csv(DATA / "retail_sales_raw.csv", index=False)

# ---------- 2. Clean ----------
before = len(df)
df = df.drop_duplicates(subset="order_id").copy()
df["city"] = df["city"].fillna("Unknown")
df["order_date"] = pd.to_datetime(df["order_date"])
df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount_pct"] / 100)).round(2)
df["month"] = df["order_date"].dt.to_period("M").astype(str)
sales = df[df["returned"] == 0].copy()          # completed sales only
df.to_csv(DATA / "retail_sales_clean.csv", index=False)

# ---------- 3. KPIs ----------
total_revenue = sales["revenue"].sum()
total_orders = len(sales)
aov = total_revenue / total_orders
return_rate = df["returned"].mean() * 100
by_category = sales.groupby("category")["revenue"].sum().sort_values(ascending=False)
by_city = sales.groupby("city")["revenue"].sum().sort_values(ascending=False)
by_month = sales.groupby("month")["revenue"].sum()
by_payment = sales.groupby("payment_method")["revenue"].sum().sort_values(ascending=False)
top_products = sales.groupby("product")["revenue"].sum().sort_values(ascending=False).head(10)
repeat = sales.groupby("customer_id").size()
repeat_rate = (repeat > 1).mean() * 100

# ---------- 4. SQL analysis (SQLite) ----------
conn = sqlite3.connect(DATA / "retail_sales.db")
sales.to_sql("sales", conn, if_exists="replace", index=False)
queries = {
    "revenue_by_category": "SELECT category, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY category ORDER BY revenue DESC;",
    "revenue_by_city": "SELECT city, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY city ORDER BY revenue DESC;",
    "monthly_revenue": "SELECT month, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY month ORDER BY month;",
    "top_products": "SELECT product, category, SUM(quantity) AS units_sold, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY product, category ORDER BY revenue DESC LIMIT 10;",
    "payment_methods": "SELECT payment_method, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY payment_method ORDER BY revenue DESC;",
    "discount_impact": "SELECT discount_pct, COUNT(*) AS orders, ROUND(AVG(revenue),2) AS avg_order_value FROM sales GROUP BY discount_pct ORDER BY discount_pct;",
}
sql_text = "-- Retail Sales Analysis: SQL queries (SQLite)\n\n"
for name, q in queries.items():
    pd.read_sql(q, conn).to_csv(OUT / f"{name}.csv", index=False)
    sql_text += f"-- {name}\n{q}\n\n"
(SQL / "queries.sql").write_text(sql_text)
conn.close()

# ---------- 5. Charts ----------
plt.rcParams.update({"figure.figsize": (9, 5), "axes.titlesize": 14, "font.size": 11})
LAKH = 100000
def save(fig, name):
    fig.tight_layout(); fig.savefig(OUT / name, dpi=150); plt.close(fig)
def lakh_labels(ax, bars, horizontal=False):
    for b in bars:
        v = b.get_width() if horizontal else b.get_height()
        label = f"₹{v/LAKH:.1f} lakh"
        if horizontal:
            ax.text(v + max(ax.get_xlim()[1],1)*0.01, b.get_y()+b.get_height()/2, label, va="center", fontsize=10)
        else:
            ax.text(b.get_x()+b.get_width()/2, v, label, ha="center", va="bottom", fontsize=10)

fig, ax = plt.subplots(); (by_month/LAKH).plot(ax=ax, marker="o", color="#2563eb", linewidth=2.5)
ax.set_title("Monthly Revenue Trend (2025)\nSample retail data • completed orders only", loc="left")
ax.set_ylabel("Revenue (₹ lakh)"); ax.grid(alpha=.3); save(fig, "monthly_revenue.png")

fig, ax = plt.subplots(); bars = ax.bar(by_category.index, by_category.values, color=["#2563eb","#0ea5e9","#8b5cf6","#f59e0b","#10b981"])
ax.set_title("Revenue by Category\nElectronics drives over a third of revenue", loc="left")
ax.set_ylabel("Revenue (₹ lakh)"); ax.set_ylim(0, by_category.max()*1.18)
ax.yaxis.set_major_formatter(lambda x, pos: f"{x/LAKH:.0f}")
plt.setp(ax.get_xticklabels(), rotation=20, ha="right"); lakh_labels(ax, bars)
save(fig, "revenue_by_category.png")

fig, ax = plt.subplots(); bars = ax.barh(by_city.index[::-1], by_city.values[::-1], color="#8b5cf6")
ax.set_title("Revenue by City\nSample retail data • completed orders only", loc="left")
ax.set_xlabel("Revenue (₹ lakh)"); ax.set_xlim(0, by_city.max()*1.25)
ax.xaxis.set_major_formatter(lambda x, pos: f"{x/LAKH:.0f}"); lakh_labels(ax, bars, horizontal=True)
save(fig, "revenue_by_city.png")

fig, ax = plt.subplots(); bars = ax.barh(top_products.index[::-1], top_products.values[::-1], color="#f59e0b")
ax.set_title("Top 10 Products by Revenue\nSample retail data • completed orders only", loc="left")
ax.set_xlabel("Revenue (₹ lakh)"); ax.set_xlim(0, top_products.max()*1.3)
ax.xaxis.set_major_formatter(lambda x, pos: f"{x/LAKH:.1f}"); lakh_labels(ax, bars, horizontal=True)
save(fig, "top_products.png")

fig, ax = plt.subplots(); by_payment.plot(kind="pie", ax=ax, autopct="%1.1f%%", startangle=90)
ax.set_title("Revenue Share by Payment Method"); ax.set_ylabel("")
save(fig, "payment_methods.png")

# ---------- 6. Report ----------
best_month = by_month.idxmax()
report = f"""# Retail Sales Analysis — Project Report
**By Sneka G** | Python (Pandas, Matplotlib) + SQL (SQLite)

> Dataset: realistic sample retail data generated for this portfolio project
> (3,000 orders, Jan–Dec 2025). Methods are the same as used on real sales data.

## Business questions
1. How much revenue did the store make, and how is it trending month by month?
2. Which categories, products and cities drive revenue?
3. How do customers pay, and how often do they return products or buy again?

## Data cleaning
- Raw rows: {before}; after removing duplicate orders: {len(df)}
- Missing city values filled as "Unknown"
- Revenue calculated as quantity × unit price × (1 − discount)
- Returned orders ({return_rate:.1f}% of orders) excluded from revenue KPIs

## Key findings
- **Total revenue:** ₹{total_revenue:,.0f} from {total_orders:,} completed orders
- **Average order value:** ₹{aov:,.0f}
- **Best month:** {best_month} (₹{by_month.max():,.0f})
- **Top category:** {by_category.index[0]} (₹{by_category.iloc[0]:,.0f}, {by_category.iloc[0]/total_revenue*100:.1f}% of revenue)
- **Top city:** {by_city.index[0]} (₹{by_city.iloc[0]:,.0f})
- **Top product:** {top_products.index[0]} (₹{top_products.iloc[0]:,.0f})
- **Most used payment method by revenue:** {by_payment.index[0]}
- **Repeat customers:** {repeat_rate:.1f}% of customers ordered more than once
- **Return rate:** {return_rate:.1f}%

## Recommendations
- Protect stock and promotions for {by_category.index[0]}, the biggest revenue driver.
- Plan campaigns before the peak month ({best_month}) and investigate low months.
- Focus marketing on {by_city.index[0]} and {by_city.index[1]}, while testing offers in smaller cities.
- Keep UPI checkout smooth, since digital payments dominate revenue.
- Reduce returns with better product descriptions and quality checks.

## Files
- `analysis.py` — full reproducible analysis
- `sql/queries.sql` — SQL queries used
- `data/` — raw, cleaned data and SQLite database
- `output/` — charts and result tables (CSV)
"""
(BASE / "REPORT.md").write_text(report)
print(report)
print("Done. Charts and tables saved in output/")
