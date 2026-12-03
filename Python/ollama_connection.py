"""AI business insights for the retail sales project, using a local Ollama model.

Run from the project folder:
    python Python/ollama_connection.py

Requires: Ollama running locally, the model pulled (ollama pull llama3.2:3b),
and the packages pandas and requests.

How it works: Pandas calculates every number and ranking (the "verified facts").
The model is only asked to write a business summary from those facts, so the
figures never depend on the AI.
"""
from pathlib import Path

import pandas as pd
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"

# Works on any computer: finds the CSV relative to this script
CSV_PATH = Path(__file__).resolve().parent.parent / "Dataset" / "Retail_Sales_Cleaned.csv"

df = pd.read_csv(CSV_PATH)
print(df.head())
print(df.columns)

# 1. Overall business metrics (values are in USD)
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
profit_margin = total_profit / total_sales * 100 if total_sales != 0 else 0


def profit_table(column):
    """Sales, profit and margin for each value of a column, best profit first."""
    table = df.groupby(column)[["Sales", "Profit"]].sum()
    table["Margin %"] = table["Profit"] / table["Sales"] * 100
    return table.sort_values("Profit", ascending=False)


category_table = profit_table("Category")
region_table = profit_table("Region")

# 2. Loss-making products, with their category
product_profit = df.groupby("Product Name")["Profit"].sum().sort_values()
product_category = df.groupby("Product Name")["Category"].first()
loss_products = product_profit[product_profit < 0].head(5)
loss_table = pd.DataFrame(
    {"Profit": loss_products, "Category": product_category[loss_products.index]}
)

# 3. Verified facts, worked out by Pandas (not by the AI)
best_category = category_table.index[0]
worst_category = category_table.index[-1]
best_region = region_table.index[0]
worst_region = region_table.index[-1]
lowest_margin_category = category_table["Margin %"].idxmin()
lowest_margin_region = region_table["Margin %"].idxmin()

verified_facts = f"""
VERIFIED FACTS (calculated from the data)
- Most profitable category: {best_category} (${category_table.loc[best_category, 'Profit']:,.0f})
- Least profitable category: {worst_category} (${category_table.loc[worst_category, 'Profit']:,.0f})
- Lowest-margin category: {lowest_margin_category} ({category_table.loc[lowest_margin_category, 'Margin %']:.2f}%)
- Most profitable region: {best_region} (${region_table.loc[best_region, 'Profit']:,.0f})
- Least profitable region: {worst_region} (${region_table.loc[worst_region, 'Profit']:,.0f})
- Lowest-margin region: {lowest_margin_region} ({region_table.loc[lowest_margin_region, 'Margin %']:.2f}%)
"""

# 4. Prepare the business data for the model
business_data = f"""
RETAIL BUSINESS PERFORMANCE

Total Sales: ${total_sales:,.2f}
Total Profit: ${total_profit:,.2f}
Total Orders: {total_orders:,}
Profit Margin: {profit_margin:.2f}%

Profit and margin by Category:
{category_table.round(2).to_string()}

Profit and margin by Region:
{region_table.round(2).to_string()}

Top 5 Loss-Making Products (these products LOST money and are NOT profitable):
{loss_table.round(2).to_string()}
{verified_facts}
"""

# 5. Ask the local AI model to write the business summary
prompt = f"""
You are a retail business data analyst.

Analyze the following actual retail sales metrics.

{business_data}

Provide:
1. A short summary of business performance.
2. Important observations about categories and regions.
3. Possible reasons for losses.
4. Three practical business recommendations.

Rules:
- Use only the supplied metrics and the VERIFIED FACTS. Never contradict them.
- Products listed as loss-making are losing money. Never describe them as profitable.
- Do not state which region or category is best or worst unless it matches the VERIFIED FACTS.
- Do not invent numbers or claim that correlation proves causation.
- Keep the response simple and suitable for a business presentation.
"""

try:
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0},  # more consistent, fewer made-up details
        },
        timeout=300,
    )
    response.raise_for_status()
except requests.exceptions.RequestException as error:
    raise SystemExit(
        "Could not reach Ollama. Check that it is installed and running, "
        f"and that the model '{MODEL}' has been pulled.\nDetails: {error}"
    )

print("\n========== VERIFIED FACTS (from Pandas) ==========")
print(verified_facts)
print("========== AI BUSINESS INSIGHTS ==========\n")
print(response.json()["response"])
