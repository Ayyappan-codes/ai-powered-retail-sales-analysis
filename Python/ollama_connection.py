import requests

url = "http://localhost:11434/api/generate"

payload = {
    "model": "llama3.2:1b",
    "prompt": "Explain why a retail business should monitor profit margin.",
    "stream": False
}

response = requests.post(url, json=payload)
result = response.json()

print(result["response"])

import pandas as pd

df = pd.read_csv(
    r"C:\Users\QSPR\Downloads\Retail_Sales_Cleaned.csv"
)

print(df.head())
print(df.columns)


import requests

# 1. Calculate overall business metrics
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)

# 2. Find category performance
category_profit = (
    df.groupby("Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

# 3. Find regional performance
region_profit = (
    df.groupby("Region")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

# 4. Find loss-making products
product_profit = (
    df.groupby("Product Name")["Profit"]
    .sum()
    .sort_values()
)

loss_products = product_profit[product_profit < 0].head(5)

# 5. Prepare the business data
business_data = f"""
RETAIL BUSINESS PERFORMANCE

Total Sales: ${total_sales:,.2f}
Total Profit: ${total_profit:,.2f}
Total Orders: {total_orders:,}
Profit Margin: {profit_margin:.2f}%

Profit by Category:
{category_profit.to_string()}

Profit by Region:
{region_profit.to_string()}

Top 5 Loss-Making Products:
{loss_products.to_string()}
"""

# 6. Send the data to the local AI model
prompt = f"""
You are a retail business data analyst.

Analyze the following actual retail sales metrics.

{business_data}

Provide:
1. A short summary of business performance.
2. Important observations about categories and regions.
3. Possible reasons for losses.
4. Three practical business recommendations.

Use only the supplied metrics.
Do not invent numbers or claim that correlation proves causation.
Keep the response simple and suitable for a business presentation.
"""

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.2:1b",
        "prompt": prompt,
        "stream": False
    }
)

result = response.json()

print("\n========== AI BUSINESS INSIGHTS ==========\n")
print(result["response"])
