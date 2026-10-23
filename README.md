# GenAI Sales Analytics
**Portfolio project | Python, Pandas, SQL, Power BI | Fresher-friendly**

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
1. Extract ZIP and open the `GenAI-Sales-Analytics` folder in VS Code.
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

## Data and GenAI note
The included 1,500-row dataset is synthetic, not real company data. The business-insight generator uses transparent rule-based text and works offline; it does not call an external LLM. You can extend the project with an LLM API after learning API keys, privacy, and output validation.

## Resume integrity
Run the code and use your actual output values. Describe it as a synthetic-data portfolio case study unless you replace the dataset with a documented real-data source.
