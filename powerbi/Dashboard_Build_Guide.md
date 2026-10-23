# Power BI Dashboard Build Guide

1. Open Power BI Desktop → Get Data → Text/CSV → select `data/sales_data.csv`.
2. Rename the table to `Sales`; set `order_date` to Date, and revenue/cost/profit to Decimal Number or Currency.
3. Create measures from `DAX_Measures.dax` (Modeling → New measure).
4. Build a one-page dashboard:
   - KPI cards: Total Revenue, Total Profit, Total Orders, Units Sold, Profit Margin %.
   - Line chart: `order_date` by month with Total Revenue and Total Profit.
   - Bar chart: category vs Total Revenue.
   - Bar chart: region vs Total Revenue.
   - Bar chart: top products vs Total Revenue.
   - Donut chart: sales_channel by Total Revenue.
   - Table: product_name, Total Revenue, Total Profit, Profit Margin %.
   - Slicers: order_date, region, category, sales_channel, customer_segment.
5. Save as `GenAI_Sales_Analytics.pbix` inside this folder.

A `.pbix` file is not included because it must be created and saved in Power BI Desktop.
