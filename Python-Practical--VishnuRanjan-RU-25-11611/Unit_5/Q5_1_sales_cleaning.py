# Name:  Vishnu Ranjan
# Roll Number (ERP): RU-25-11611
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

# ---- 1. Create raw data (with NaN values and 2 duplicate rows) ----
data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                 1011, 1012, 1013, 1014, 1015, 1003, 1010],
    "Date": ["2026-01-05", "2026-01-12", "2026-01-18", "2026-02-02", "2026-02-09",
             "2026-02-15", "2026-03-01", "2026-03-10", "2026-03-22", "2026-04-04",
             "2026-04-18", "2026-05-03", "2026-05-20", "2026-06-07", "2026-06-25",
             "2026-01-18", "2026-04-04"],
    "Region": ["North", "South", "East", "West", "North", "South", np.nan, "West",
               "North", "East", "South", "West", "North", "East", "South", "East", "East"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery",
                 "Electronics", np.nan, "Grocery", "Clothing", "Electronics", "Clothing",
                 "Grocery", "Electronics", "Clothing", "Grocery", "Clothing"],
    "Product": ["Laptop", "Jacket", "Rice", "Phone", "Jeans", "Wheat", "Tablet", "Shirt",
                "Oil", "Shoes", "Camera", "Dress", "Sugar", "Monitor", "Scarf", "Rice", "Shoes"],
    "Units_Sold": [5, 12, 40, 8, 15, 35, np.nan, 20, 50, 10, 4, 18, np.nan, 6, 25, 40, 10],
    "Unit_Price": [55000, 2500, 60, 30000, 1800, 45, 25000, 900, 150, 3200,
                   42000, 2200, 50, np.nan, 600, 60, 3200],
}
df = pd.DataFrame(data)
print("RAW DATA (", df.shape[0], "rows ):")
print(df)

print("\nMissing values per column:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

# ---- 2. Remove duplicates ----
df = df.drop_duplicates().reset_index(drop=True)
print("\nAfter removing duplicates:", df.shape)

# ---- 3. Impute: numeric -> median, categorical -> mode ----
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
df["Date"] = pd.to_datetime(df["Date"])
print("Missing values after cleaning:", df.isna().sum().sum())

# ---- 4. Total_Sales using Series arithmetic ----
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# Series alignment demo: index-aligned addition of two Series
north_sales = df[df["Region"] == "North"].set_index("Order_ID")["Total_Sales"]
south_sales = df[df["Region"] == "South"].set_index("Order_ID")["Total_Sales"]
aligned = north_sales.add(south_sales, fill_value=0)     # aligned on Order_ID labels
print("\nAligned Series (North + South, aligned on Order_ID):\n", aligned)

print("\nCLEANED DATA:")
print(df)

# ---- 5. loc / iloc filtering ----
print("\nloc: Orders with Total_Sales > 100000 (Order_ID, Product, Total_Sales):")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Total_Sales"]])

print("\niloc: first 3 rows, first 4 columns:")
print(df.iloc[:3, :4])

print("\nloc: Electronics orders in the North or South region:")
print(df.loc[(df["Category"] == "Electronics") & (df["Region"].isin(["North", "South"]))])

# ---- 6. Grouped summaries ----
print("\nSummary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))

print("\nSummary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))

print("\nSummary by Region and Category:")
print(df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"]).round(2))

# ---- 7. describe() ----
print("\nDescriptive statistics:")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned data to cleaned_sales.csv")
