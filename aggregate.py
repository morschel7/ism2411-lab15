
# ISM2411 - Lab 15
# Aggregate & Chart - Capstone Warm-up
# Lucas Camargo Morschel


# SELF-ASSESSMENT - LAB 15


# 1. I think my charts communicate the main findings
# pretty clearly because they have titles and labels.
# The bar charts make it easy to compare revenue, and
# the line chart shows how sales change over time.
# The histogram also shows that most orders are small,
# while a few large orders make the average higher.
# I would add exact dollar amounts to the charts if
# I wanted someone to understand them even faster.

# 2. For the first chart, South generated $605,454.95
# in revenue, about 28.61% above the regional average.
# For the second chart, December had the highest
# revenue at $199,684.11, which was 26.48% above
# the monthly average.
# For the third chart, the average order was $409.32,
# compared to a median of $144.99. This shows that
# larger orders pull the average up.

# 3. One thing I had to pay attention to was choosing
# the right chart for each business question. I also
# learned that getting the numbers right is only part
# of the process. For the capstone, I want to make
# sure my charts are easy to understand and my
# findings are supported by actual data.




import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Exercise 1 - Revenue by Region
# Business question: Which region generates the most revenue?

df = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print("Dataset shape:", df.shape)

# Group sales by region and sort from highest to lowest.
region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

print("\nExercise 1 - Revenue by Region:")
print(region_revenue)

# A bar chart makes it easy to compare the regions.
plt.figure(figsize=(9, 5))

plt.bar(
    region_revenue["region"],
    region_revenue["revenue"],
    color="steelblue"
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.grid(axis="y", alpha=0.2)
plt.tight_layout()

plt.savefig(
    "charts/q1_revenue_by_region.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close()

# Report the region with the highest revenue.
top = region_revenue.iloc[0]

print(
    f"\nThe top region is {top['region']} "
    f"with ${top['revenue']:,.2f} in revenue."
)

print("Chart saved successfully!")



# Exercise 2 - Monthly Revenue Trend
# Business question: Which month had the highest revenue?

# Extract the month from each order date.
df["month"] = df["order_date"].dt.month

# Calculate total revenue for each month.
monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reset_index()
    .sort_values("month")
)

print("\nExercise 2 - Monthly Revenue Trend:")
print(monthly_revenue)

# A line chart shows how revenue changes over time.
plt.figure(figsize=(10, 5))

plt.plot(
    monthly_revenue["month"],
    monthly_revenue["revenue"],
    marker="o",
    color="seagreen",
    linewidth=2
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "charts/q2_monthly_trend.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close()

# Find the peak month and compare it with the average.
peak = monthly_revenue.loc[
    monthly_revenue["revenue"].idxmax()
]

average_monthly = monthly_revenue["revenue"].mean()

percentage_above = (
    (peak["revenue"] - average_monthly)
    / average_monthly
) * 100

print(
    f"\nMonth {int(peak['month'])} had the highest revenue "
    f"at ${peak['revenue']:,.2f}, which is "
    f"{percentage_above:.2f}% above the monthly average."
)

print("Chart saved successfully!")



# Exercise 3 - Order Size Distribution
# Business question: Are most orders small or large?

print("\nExercise 3 - Order Size Distribution")

# Calculate the average and median order revenue.
mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

# A histogram shows how order values are distributed.
plt.figure(figsize=(10, 5))

# Exercise 5 - Seaborn version of Exercise 3
# Seaborn lets me refer to the DataFrame column by name,
# which makes the plotting code easier to read.

sns.histplot(
    data=df,
    x="revenue",
    bins=20,
    color="mediumseagreen",
    edgecolor="black",
    alpha=0.8
)

plt.title("Distribution of Order Revenue")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.grid(axis="y", alpha=0.2)
plt.tight_layout()

plt.savefig(
    "charts/q3_order_distribution.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close()

print("Chart saved successfully!")

# Compare the mean and median to help understand
# whether unusually large orders affect the average.
if mean_order > median_order:
    print(
        "The distribution appears right-skewed because "
        "the mean is higher than the median. Large orders "
        "pull the average up, so the median is a better "
        "measure of a typical order."
    )
else:
    print(
        "The mean is not higher than the median. "
        "The histogram should be examined to determine "
        "the distribution's shape."
    )



# Exercise 4 - Custom Business Question
# Business question: Which product category makes
# the most money for the company?

print("\nExercise 4 - Revenue by Product Category")

# Calculate total revenue for each product category.
category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=True)
)

print("\nRevenue by product category:")
print(category_revenue)

# I chose a horizontal bar chart because it makes
# comparing categories easy and keeps long names readable.
fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(
    category_revenue["product_category"],
    category_revenue["revenue"],
    color="mediumpurple"
)

ax.set_title("Total Revenue by Product Category")
ax.set_xlabel("Total Revenue ($)")
ax.set_ylabel("Product Category")
ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)

plt.tight_layout()

plt.savefig(
    "charts/q4_custom.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close()

# Identify the product category with the most revenue.
top_category = category_revenue.iloc[-1]

print(
    f"\nThe highest-revenue product category is "
    f"{top_category['product_category']} with "
    f"${top_category['revenue']:,.2f} in total revenue."
)

print("Chart saved successfully!")


# Exercise 6 - Multiple Aggregations
# Business question: Which region has the most orders,
# and which has the highest average order value?

print("\nExercise 6 - Multiple Aggregations")

# Calculate total revenue and number of orders
# for each region in one call using .agg().
region_stats = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("order_id", "count")
    )
    .reset_index()
)

# Calculate average revenue per order.
region_stats["average_order_value"] = (
    region_stats["total_revenue"]
    / region_stats["order_count"]
)

print("\nRegional Sales Statistics:")
print(region_stats.to_string(index=False))

# Find the region with the most orders.
most_orders = region_stats.loc[
    region_stats["order_count"].idxmax()
]

# Find the region with the highest average order value.
highest_average = region_stats.loc[
    region_stats["average_order_value"].idxmax()
]

print(
    f"\nRegion with the most orders: "
    f"{most_orders['region']} "
    f"({int(most_orders['order_count'])} orders)"
)

print(
    f"Region with the highest average order value: "
    f"{highest_average['region']} "
    f"(${highest_average['average_order_value']:,.2f})"
)



# Exercise 6 - My findings

# South had the most orders with 1,465. It also made the
# most total revenue, but North had the highest average
# order value at $454.00.

# This shows that having more orders does not always
# mean having the biggest average sale.


