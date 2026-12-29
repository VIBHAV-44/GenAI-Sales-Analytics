# Automated Sales Reporting
**Python, Pandas, SQL** | Practice project with synthetic (made-up) data

One Python script turns sales data into summary tables and a written insights report. The text is rule-based and does not use an AI model.

## Main results
| Measure | Value |
|---|---|
| Orders | 1,500 |
| Total revenue | ₹181,069 |
| Total profit | ₹89,520 |
| Profit margin | 49.4% |
| Top category by revenue | Accessories |
| Top region by revenue | North |
| Top product by revenue | Mechanical Keyboard |

The Power BI dashboard is not built yet. DAX measures and a build guide are ready.

## Business scenario
A retail business wants to understand sales trends, profitability, product/category performance, regional contribution and customer purchasing patterns. This project demonstrates a complete analysis workflow using clearly labeled synthetic demo data.

## Questions
1. What are total revenue, profit, profit margin and average order value?
2. Which products and categories generate the most revenue?
3. Which regions and sales channels contribute most?
4. How do sales and profit change month by month?
5. Which products have relatively low profit and need further investigation?
6. How do discount levels relate to revenue and profit?

## Contents
- `data/`: synthetic CSV dataset
- `python/`: Pandas analysis and report generation
- `sql/`: SQLite-compatible business queries
- `powerbi/`: DAX measures and dashboard build guide
- `reports/`: walkthrough and findings template
- `outputs/`: created when you run the analysis

## Run in VS Code (Windows)
1. Clone this repository and open the folder in VS Code.
2. Terminal → New Terminal.
3. Run:
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\activate
   pip install -r requirements.txt
   python python/run_analysis.py
   ```
   If `py` is unavailable, try `python`.
4. Results are saved in `outputs/`.

## Power BI
Import `data/sales_data.csv`, follow `powerbi/Dashboard_Build_Guide.md`, create measures from `powerbi/DAX_Measures.dax`, and save the PBIX locally. A PBIX is not fabricated here; build it in Power BI Desktop.

## Data note
The 1,500-row dataset is synthetic, not real company data.
