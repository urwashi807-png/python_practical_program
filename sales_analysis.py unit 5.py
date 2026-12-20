import pandas as pd
import numpy as np

# Step 1: Create Sales DataFrame

data = {
    "Order_ID": [
        101, 102, 103, 104, 105,
        106, 107, 108, 109, 110,
        111, 112, 113, 114, 115,
        101, 102
    ],

    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10", "2026-12-11", "2026-12-12",
        "2026-12-13", "2026-12-14", "2026-12-15",
        "2026-12-01", "2026-12-02"
    ],

    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East",
        "North", "South"
    ],

    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food",
        "Electronics", "Clothing"
    ],

    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile",
        "Jeans", "Wheat", "Tablet", "Shoes",
        "Sugar", "Camera", "Jacket", "Oil",
        "Mouse", "T-Shirt", "Milk",
        "Laptop", "Shirt"
    ],

    "Units_Sold": [
        5, 10, 20, np.nan, 8,
        15, 7, 12, 25, 6,
        np.nan, 18, 9, 14, 30,
        5, 10
    ],

    "Unit_Price": [
        40000, 800, 50, 15000, np.nan,
        60, 12000, 1500, 45, 25000,
        900, 100, 500, 700, 60,
        40000, 800
    ]
}

df = pd.DataFrame(data)

print("\n===== ORIGINAL DATA =====")
print(df)

# Step 2: Remove Duplicate Rows

df = df.drop_duplicates()

print("\n===== AFTER REMOVING DUPLICATES =====")
print(df)

# Step 3: Handle Missing Values

df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Fill categorical missing values using mode

for column in ["Region", "Category", "Product"]:

    if df[column].isnull().any():
        df[column] = df[column].fillna(
            df[column].mode()[0]
        )

print("\n===== CLEANED DATA =====")
print(df)

# Step 4: Calculate Total Sales Using Series

units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\n===== TOTAL SALES =====")
print(df[["Order_ID", "Product", "Total_Sales"]])

# Step 5: DataFrame Indexing Using loc

print("\n===== LOC INDEXING =====")

print(
    df.loc[df["Total_Sales"] > 5000,
           ["Order_ID", "Product", "Total_Sales"]]
)

# Step 6: DataFrame Indexing Using iloc

print("\n===== ILOC INDEXING =====")

print(df.iloc[0:5, 0:5])

# Step 7: Region Wise Aggregation

print("\n===== REGION WISE SUMMARY =====")

region_summary = df.groupby("Region").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(region_summary)

# Step 8: Category Wise Aggregation

print("\n===== CATEGORY WISE SUMMARY =====")

category_summary = df.groupby("Category").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(category_summary)

# Step 9: Describe Function

print("\n===== STATISTICAL DESCRIPTION =====")

print(df.describe())

# Step 10: Save Cleaned Data

df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned Sales Data Saved Successfully!")

print("\n===== PROGRAM COMPLETED =====")