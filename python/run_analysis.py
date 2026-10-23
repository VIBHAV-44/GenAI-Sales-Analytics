from pathlib import Path
import sys
import pandas as pd

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sales_data.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["order_date"])
required = {"order_id","order_date","customer_id","product_name","category","region","quantity","revenue","cost","profit"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")
assert df.order_id.is_unique, "Expected one row per order in this demo dataset"
assert df.quantity.gt(0).all()
assert df.revenue.ge(0).all()

total_revenue = df.revenue.sum()
total_profit = df.profit.sum()
orders = df.order_id.nunique()
kpis = pd.DataFrame([
    ["Total Orders", orders],
    ["Units Sold", int(df.quantity.sum())],
    ["Total Revenue", round(total_revenue,2)],
    ["Total Cost", round(df.cost.sum(),2)],
    ["Total Profit", round(total_profit,2)],
    ["Profit Margin (%)", round(total_profit/total_revenue*100,2) if total_revenue else 0],
    ["Average Order Value", round(total_revenue/orders,2) if orders else 0],
], columns=["metric","value"])
kpis.to_csv(OUT/"kpi_summary.csv",index=False)

monthly = df.assign(month=df.order_date.dt.to_period("M").astype(str)).groupby("month",as_index=False).agg(
    revenue=("revenue","sum"), profit=("profit","sum"), orders=("order_id","nunique"), units_sold=("quantity","sum"))
monthly.to_csv(OUT/"monthly_sales.csv",index=False)

for col, filename in [("category","sales_by_category.csv"),("region","sales_by_region.csv"),
                      ("sales_channel","sales_by_channel.csv"),("customer_segment","sales_by_segment.csv"),
                      ("product_name","sales_by_product.csv")]:
    result=df.groupby(col,as_index=False).agg(revenue=("revenue","sum"),profit=("profit","sum"),
        orders=("order_id","nunique"),units_sold=("quantity","sum")).sort_values("revenue",ascending=False)
    result.to_csv(OUT/filename,index=False)

customers=df.groupby("customer_id",as_index=False).agg(
    revenue=("revenue","sum"),orders=("order_id","nunique"),last_order=("order_date","max"))
snapshot=df.order_date.max()+pd.Timedelta(days=1)
customers["recency_days"]=(snapshot-customers.last_order).dt.days
customers["customer_type"]=customers.orders.map(lambda x:"Repeat" if x>1 else "One-time")
customers.to_csv(OUT/"customer_summary.csv",index=False)

by_discount=df.assign(discount_band=pd.cut(df.discount_pct,[-0.001,0,0.05,0.10,0.15,1],
    labels=["No discount","Up to 5%","6–10%","11–15%","Above 15%"])).groupby("discount_band",observed=False,as_index=False).agg(
    revenue=("revenue","sum"),profit=("profit","sum"),order_lines=("order_id","count"))
by_discount.to_csv(OUT/"discount_analysis.csv",index=False)

category=df.groupby("category").revenue.sum().sort_values(ascending=False)
region=df.groupby("region").revenue.sum().sort_values(ascending=False)
product=df.groupby("product_name").agg(revenue=("revenue","sum"),profit=("profit","sum"))
top_product=product.revenue.idxmax()
low_profit=product.profit.idxmin()
best_month=monthly.loc[monthly.revenue.idxmax(),"month"]
insights=[
    f"Total revenue is ₹{total_revenue:,.2f} across {orders:,} orders.",
    f"Total profit is ₹{total_profit:,.2f}; profit margin is {total_profit/total_revenue*100:.1f}%." if total_revenue else "No revenue recorded.",
    f"Top category by revenue: {category.index[0]} (₹{category.iloc[0]:,.2f}).",
    f"Top region by revenue: {region.index[0]} (₹{region.iloc[0]:,.2f}).",
    f"Top product by revenue: {top_product} (₹{product.loc[top_product,'revenue']:,.2f}).",
    f"Highest-revenue month: {best_month}.",
    f"Product with lowest total profit: {low_profit} (₹{product.loc[low_profit,'profit']:,.2f}); investigate cost, price and discount structure."
]
(OUT/"generated_business_insights.md").write_text("# Generated Business Insights\n\n" + "\n".join(f"- {x}" for x in insights) + "\n",encoding="utf-8")
print("Analysis complete. Check outputs/.")
print(kpis.to_string(index=False))
print("\nBusiness insights:")
print("\n".join(f"- {x}" for x in insights))
