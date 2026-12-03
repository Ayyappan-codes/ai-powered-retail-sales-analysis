# AI-Powered Retail Sales Analysis & Business Intelligence System

An end-to-end retail analytics project: data cleaning and EDA in **Python**, business queries in **SQL (SQLite)**, an interactive **Power BI** dashboard, and an AI insight panel that **rewrites itself whenever you change the filters**, powered by a **local LLM running on Ollama**.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-SQLite-003B57?style=flat&logo=sqlite&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=flat&logo=powerbi&logoColor=black)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-000000?style=flat)

## Dashboard Preview

**All data selected**

![Power BI dashboard, all data](images/dashboard.png)

**Filtered to the Central region.** The KPIs, charts and AI insight all update.

![Power BI dashboard, Central region](images/dashboard_central.png)

## Business Problem

A retailer is growing sales but wants to know **where profit is actually being made or lost**: which categories, regions, customer segments and products drive profit, and what is holding margins back. This project answers those questions with SQL and Python analysis, presents them in an interactive Power BI dashboard, and uses a local AI model to turn the numbers into plain-English recommendations.

## Dataset

- **Rows:** 9,994 order lines | **Orders:** 5,009 | **Customers:** 793
- **Period:** January 2014 to December 2017
- **Fields:** order and ship dates, segment, region, state, city, category, sub-category, product, sales, quantity, discount, profit, shipping days
- **Quality:** cleaned file has no missing values and no duplicate rows
- **Currency:** USD

## Key Insights

Calculated from the full dataset (2014-2017):

| Metric | Value |
|---|---|
| Total sales | $2.30M |
| Total profit | $286.4K |
| Overall profit margin | 12.47% |
| Sales growth 2014 to 2017 | $484K to $733K (+51%) |

1. **Furniture sells a lot but earns little.** It is 32.3% of sales but only 6.4% of profit, with a 2.49% margin, versus 17.4% for Technology and 17.0% for Office Supplies.
2. **Heavy discounts are linked to losses.** Order lines with no discount earn a 29.5% margin. Lines discounted more than 20% (13.9% of all lines) lost about **$135K combined**, while all lines with discounts up to 20% earn a 21.8% margin.
3. **Three sub-categories lose money:** Tables (-$17.7K, -8.56% margin), Bookcases (-$3.5K) and Supplies (-$1.2K).
4. **The Central region has the weakest margin (7.92%)** despite 21.8% of sales, and it gives the deepest discounts on average (24.0% versus 10.9% in the West). Central Furniture is loss-making (-1.75% margin).
5. **The West is the strongest region:** 14.94% margin and 37.9% of total profit.
6. **Profit is concentrated.** Copiers, Phones and Accessories are the top profit sub-categories. The Canon imageCLASS 2200 Advanced Copier is the single most profitable product ($25.2K), while the Cubify CubeX 3D Printer (double head) is the biggest loser (-$8.9K).
7. **Consumers are half of sales (50.6%) but have the lowest margin (11.55%)**; Home Office has the highest (14.03%).

**Recommendations**
- Review and cap discounts above 20%, starting with Furniture and the Central region.
- Re-check pricing and supplier costs for Tables and Bookcases.
- Shift marketing focus toward high-margin categories such as Technology and Office Supplies.

> These findings show associations in the data, not proven causes.

## What This Project Does

- **Data cleaning and EDA:** prepares the retail dataset and explores sales and profit patterns with charts
- **SQL analysis:** business queries on a SQLite database (`retail_sales.db`)
- **Power BI dashboard:** KPIs, slicers (date, region, category, segment), monthly trend, category split, regional profit and product profit
- **Dynamic AI insight panel:** a Python visual inside Power BI takes whatever data the slicers currently select, calculates the facts with Pandas, sends them to a local LLM through Ollama and shows a short business insight that changes with the filters
- **Standalone AI script:** `ollama_connection.py` produces a full-dataset insight report from the command line

## Workflow

```
Retail CSV Dataset
        ↓
Google Colab: Python data cleaning, EDA and SQL analysis
        ↓
SQLite Database (retail_sales.db)
        ↓
Cleaned CSV Dataset
        ↓
Power BI Dashboard: KPIs, charts and slicers
        ↓
Filtered data → Python visual (Pandas facts) → Ollama (local LLM)
        ↓
AI insight panel that updates with every filter change
```

## Tech Stack

| Area | Tools |
|---|---|
| Programming | Python, Pandas, Matplotlib / Seaborn |
| Database | SQL, SQLite |
| Visualization | Power BI |
| AI | Ollama (`llama3.2:3b`), Python `requests` |
| Environment | Google Colab, Jupyter / Anaconda |

## Project Structure

```
AI_Powered_Retail_Sales_Analysis_Project/
├── Database/
│   └── retail_sales.db
├── Dataset/
│   └── Retail_Sales_Cleaned.csv
├── Documentation/
├── PowerBi/
│   └── AI_Integrated_Sales_and_Profit_Analysis.pbix
├── Python/
│   ├── AI_Retail_Sales_Analysis.ipynb
│   ├── ollama_connection.py
│   └── powerbi_python_visual.py
├── images/
└── README.md
```

## How to Run

### 1. Notebook (cleaning, EDA, SQL)
1. Open `Python/AI_Retail_Sales_Analysis.ipynb` in Google Colab.
2. Run the cells in order. Upload `Dataset/Retail_Sales_Cleaned.csv` if asked.

### 2. Power BI dashboard
1. Open `PowerBi/AI_Integrated_Sales_and_Profit_Analysis.pbix` in Power BI Desktop.
2. If the data source is missing: **Transform data → Data source settings**, then point it to `Dataset/Retail_Sales_Cleaned.csv`.
3. Click **Refresh**.

### 3. Set up Ollama (needed for the AI insight panel)
1. Install [Ollama](https://ollama.com) and make sure it is running.
2. Download the model:
   ```bash
   ollama pull llama3.2:3b
   ```
3. Install the Python packages:
   ```bash
   pip install requests pandas matplotlib
   ```
4. In Power BI Desktop go to **File → Options → Python scripting** and select the Python environment that has these packages.

### 4. Dynamic AI insight panel in Power BI
The panel is a Python visual that runs `Python/powerbi_python_visual.py`.
1. Add a **Python visual** to the report page.
2. Put these fields in **Values**: `Row ID`, `Order ID`, `Category`, `Region`, `Product Name`, `Sales`, `Profit`. (`Row ID` stops Power BI from removing duplicate rows, which would change the totals.)
3. Paste the script into the Python script editor and run it.
4. Change any slicer (date, region, category, segment) and the insight refreshes. It can take a few seconds because the local model writes a new answer each time.

### 5. Standalone AI report (optional)
Run from the project folder (the script finds the CSV automatically):
```bash
python Python/ollama_connection.py
```

## How the AI Part Works

Both scripts follow the same rule: **Pandas calculates every number and ranking, and the model only writes the wording.**

1. Power BI passes the rows that match the current filters to the Python visual.
2. Pandas works out sales, profit, margin, profit by category and region, loss-making products, and a list of verified facts (for example, the most profitable region for this selection).
3. Those facts go to the local model with strict rules: never contradict the facts, never describe loss-making products as profitable, do not guess causes and do not invent numbers.
4. The model's short insight is shown in the dashboard next to a header of Pandas-calculated figures.

- It uses an existing open model (`llama3.2:3b`) running locally. It is **not** a model trained from scratch.
- Running locally keeps the data on your machine and needs no paid API.
- **Limitation:** this is a small model, so its wording can occasionally be imperfect. The KPIs, charts and the figures in the insight header come from Pandas and SQL, not from the model. Review the AI text against them before relying on it.

## Troubleshooting

| Problem | Fix |
|---|---|
| CSV file not found | Run the script from the project folder, or update the data source path in Power BI |
| `No module named requests` | `python -m pip install requests pandas` in the same environment you run the script from |
| Ollama connection error | Check that Ollama is installed and running and that the model has been downloaded |
| Power BI Python visual does not run | **Options → Python scripting**, then select the environment that has the required packages |
| AI insight says "Could not reach Ollama" | Start Ollama and check that `llama3.2:3b` has been pulled |
| Insight takes long to update | The local model runs on your CPU. Use `llama3.2:1b` in the script for faster (less polished) answers |
| Totals in the insight look wrong | Make sure `Row ID` is in the visual's Values so duplicate rows are not removed |

Please do not rename CSV columns unless you also update the notebook, Power BI report and Python script.

## Author

**Ayyappan N** | Data Analyst: Python, SQL, Power BI, Advanced Excel
[LinkedIn](https://www.linkedin.com/in/ayyappan-n-2003ak/) · [GitHub](https://github.com/Ayyappan-codes) · ayyappan23akash@gmail.com
