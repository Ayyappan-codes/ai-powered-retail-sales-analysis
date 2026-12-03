# Power BI Python visual: dynamic AI business insight for the CURRENT filters.
#
# Fields to drag into the visual's Values well (all from Retail_Sales_Cleaned):
#   Row ID, Order ID, Category, Region, Product Name, Sales, Profit
# (Row ID stops Power BI from removing duplicate rows, which would change the totals.)
#
# Requirements: Ollama running locally with the model pulled (ollama pull llama3.2:3b)
# and Power BI pointed at a Python environment that has pandas, requests and matplotlib.
import textwrap

import matplotlib.pyplot as plt
import pandas as pd
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"

df = dataset.copy()  # `dataset` is supplied by Power BI and already respects every slicer


def show(title, header, body):
    """Draw the text in the visual."""
    # matplotlib treats text between two $ signs as a math formula, so escape them
    title, header, body = (t.replace("$", r"\$") for t in (title, header, body))
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.axis("off")
    ax.text(0.0, 1.0, title, fontsize=11, fontweight="bold", va="top", transform=ax.transAxes)
    ax.text(0.0, 0.93, header, fontsize=8.5, color="#0B5394", va="top", transform=ax.transAxes)
    wrapped = "\n".join(textwrap.fill(line, 95) if line.strip() else "" for line in body.split("\n"))
    ax.text(0.0, 0.84, wrapped, fontsize=8.5, va="top", transform=ax.transAxes)
    plt.tight_layout()
    plt.show()


ALL_COUNTS = {"Category": 3, "Region": 4}  # number of values in the full dataset


def selection_label(column):
    values = sorted(df[column].dropna().unique())
    if len(values) >= ALL_COUNTS[column]:
        return "All"
    return ", ".join(values)


def usd(value):
    """Format dollars with the minus sign in front: -$2,871."""
    return f"-${abs(value):,.0f}" if value < 0 else f"${value:,.0f}"


if df.empty or df["Sales"].sum() == 0:
    show("AI Business Insight", "", "No data for the current selection.")
else:
    # 1. Numbers calculated by Pandas (never by the AI)
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order ID"].nunique()
    margin = total_profit / total_sales * 100

    def profit_table(column):
        t = df.groupby(column)[["Sales", "Profit"]].sum()
        t["Margin %"] = t["Profit"] / t["Sales"] * 100
        return t.sort_values("Profit", ascending=False)

    cat_t, reg_t = profit_table("Category"), profit_table("Region")

    product_profit = df.groupby("Product Name")["Profit"].sum().sort_values()
    product_cat = df.groupby("Product Name")["Category"].first()
    loss = product_profit[product_profit < 0].head(3)
    loss_t = pd.DataFrame({"Profit": loss, "Category": product_cat[loss.index]})

    # 2. Verified facts (only ranked when more than one group is selected)
    facts = []
    if len(cat_t) > 1:
        facts.append(f"Most profitable category: {cat_t.index[0]} ({usd(cat_t['Profit'].iloc[0])}); "
                     f"least profitable: {cat_t.index[-1]} ({usd(cat_t['Profit'].iloc[-1])})")
        facts.append(f"Highest-margin category: {cat_t['Margin %'].idxmax()} ({cat_t['Margin %'].max():.2f}%); "
                     f"lowest-margin category: {cat_t['Margin %'].idxmin()} ({cat_t['Margin %'].min():.2f}%)")
    if len(reg_t) > 1:
        facts.append(f"Most profitable region: {reg_t.index[0]} ({usd(reg_t['Profit'].iloc[0])}); "
                     f"least profitable: {reg_t.index[-1]} ({usd(reg_t['Profit'].iloc[-1])})")
        facts.append(f"Highest-margin region: {reg_t['Margin %'].idxmax()} ({reg_t['Margin %'].max():.2f}%); "
                     f"lowest-margin region: {reg_t['Margin %'].idxmin()} ({reg_t['Margin %'].min():.2f}%)")
    facts_text = "\n".join(f"- {f}" for f in facts) or "- Only one category and one region are selected."

    scope = f"Region: {selection_label('Region')} | Category: {selection_label('Category')}"
    header = (f"{scope}  |  Sales ${total_sales:,.0f}  |  Profit ${total_profit:,.0f}  |  "
              f"Margin {margin:.2f}%  |  Orders {total_orders:,}")

    # 3. Prompt for the local model
    prompt = f"""You are a retail business data analyst.

CURRENT SELECTION: {scope}
Total Sales: ${total_sales:,.2f}
Total Profit: ${total_profit:,.2f}
Total Orders: {total_orders:,}
Profit Margin: {margin:.2f}%

Profit and margin by Category:
{cat_t.round(2).to_string()}

Profit and margin by Region:
{reg_t.round(2).to_string()}

Loss-making products (these LOST money and are NOT profitable):
{loss_t.round(2).to_string() if len(loss_t) else "None in this selection"}

VERIFIED FACTS:
{facts_text}

Write a short business insight for this selection:
- Summary: 2 sentences.
- Observations: 3 bullet points.
- Recommendations: 2 bullet points.

Rules:
- Use only the data above and never contradict the VERIFIED FACTS.
- Never describe loss-making products as profitable.
- Do not guess reasons or causes. Do not invent numbers.
- Maximum 130 words."""

    # 4. Ask Ollama and draw the answer
    try:
        r = requests.post(
            OLLAMA_URL,
            json={"model": MODEL, "prompt": prompt, "stream": False,
                  "options": {"temperature": 0, "num_predict": 300}},
            timeout=180,
        )
        r.raise_for_status()
        answer = r.json()["response"].replace("**", "")
    except requests.exceptions.RequestException:
        answer = "Could not reach Ollama. Start Ollama and check that the model has been pulled."

    show("AI Business Insight (updates with filters)", header, answer)
