import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
import os

PRIMARY_BLUE = "#1F77B3"
GRID_COLOR = "#D9E2EC"
TEXT_COLOR = "#333333"


def save_bar_chart(data, title, xlabel, ylabel, output_path):
    fig, ax = plt.subplots(figsize=(9, 5.5), dpi=160)

    data.plot(kind="bar", ax=ax, color=PRIMARY_BLUE, edgecolor="#155A86", width=0.7)
    ax.set_title(title, fontsize=16, color=TEXT_COLOR, pad=16, weight="bold")
    ax.set_xlabel(xlabel, fontsize=12, color=TEXT_COLOR, labelpad=10)
    ax.set_ylabel(ylabel, fontsize=12, color=TEXT_COLOR, labelpad=10)
    ax.tick_params(axis="x", labelrotation=30, labelsize=11, colors=TEXT_COLOR)
    ax.tick_params(axis="y", labelsize=11, colors=TEXT_COLOR)
    ax.yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    ax.grid(axis="y", color=GRID_COLOR, linewidth=0.8)
    ax.set_axisbelow(True)

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color("#C4CDD5")
    ax.spines["bottom"].set_color("#C4CDD5")

    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    fig.tight_layout(pad=2)
    fig.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close(fig)


# Create charts folder if it does not exist
os.makedirs("charts", exist_ok=True)

# Load dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Question 1: Which category generates the most sales?
category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
category_sales_df = category_sales.reset_index()
category_sales_df["Sales"] = category_sales_df["Sales"].map('${:,.2f}'.format)

save_bar_chart(
    category_sales,
    "Total Sales by Category",
    "Category",
    "Total Sales",
    "charts/category_sales.png"
)

with open("template.html", "r") as file:
    html = file.read()

#replace in HTML where these show for category sales
html = html.replace("{{ category_sales_table }}", category_sales_df.to_html(index=False, classes="data-table", border=0))
html = html.replace("{{ top_category }}", category_sales.idxmax())


# Question 2: Which region generates the most profit?
region_profit = df.groupby("Region")["Profit"].sum().sort_values(ascending=False)
region_profit_df = region_profit.reset_index()
region_profit_df["Profit"] = region_profit_df["Profit"].map('${:,.2f}'.format)

save_bar_chart(
    region_profit,
    "Total Profit by Region",
    "Region",
    "Total Profit",
    "charts/region_profit.png"
)

#replace in HTML where these show for region profits
html = html.replace("{{ region_profit_table }}", region_profit_df.to_html(index=False, classes="data-table", border=0))
html = html.replace("{{ top_region }}", region_profit.idxmax())


#Generate html to report.html
with open("report.html", "w") as file:
    file.write(html)

print("Report generated successfully: report.html")
