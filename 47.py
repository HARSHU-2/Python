import pandas as pd
import matplotlib.pyplot as plt
# read sales dataset
df = pd.read_csv("sales.csv")
# print(df.head())

# create revenue column
df["Revenue"] = df["Quantity"] * df["Price"]
print(df)

# Bar chart - category wise revenue
cat_revenue = df.groupby("Category")["Revenue"].sum()
print(cat_revenue)

# Visualization
cat_revenue.plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)
plt.title("Category wise revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.show()

# Pie chart - Category wise quantity sold
cat_qty = df.groupby("Category")["Quantity"].sum()
plt.pie(
    cat_qty,
    labels=cat_qty.index,
    autopct="%.2f%%",
    startangle=90
)
plt.title("Category wise quantity sold")
plt.show()

# Histogram - product price distribution
plt.hist(
    df["Price"],
    bins=6,
    color="orange",
    edgecolor="green"
)
plt.title("Distribution of Product Price")
plt.xlabel("Product Price")
plt.ylabel("No. of Product")
plt.show()

# Scatter plot - Quantity vs Revenue
plt.scatter(
    df["Quantity"],
    df["Revenue"],
    color="green",
    s=80
)
plt.title("Quantity vs Revenue")
plt.xlabel("Quantity")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()

# Line plot - Revenue by order
plt.plot(
    df["OrderID"],
    df["Revenue"],
    color="orange",
    marker="*",
)
plt.title("Revenue across orders")
plt.xlabel("OrderID")
plt.ylabel("Revenue")
plt.grid(False)
plt.show()
