import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")

print("\n===== DATASET OVERVIEW =====")
print("Rows and Columns:", df.shape)

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== COLUMN INFORMATION =====")
print(df.info())

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DUPLICATE ROWS =====")
print("Duplicates:", df.duplicated().sum())

print("\n===== DATA TYPES =====")
print(df.dtypes)

print("\n===== DATE RANGE =====")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
print("Start Date:", df["Order_Date"].min())
print("End Date:", df["Order_Date"].max())

print("\n===== SALES SUMMARY =====")
print(df["Sales"].describe())

print("\n===== PROFIT SUMMARY =====")
print(df["Profit"].describe())

print("\n===== TOTAL BUSINESS PERFORMANCE =====")
print("Total Sales: £", round(df["Sales"].sum(), 2))
print("Total Profit: £", round(df["Profit"].sum(), 2))
print("Total Orders:", df["Order_ID"].nunique() if "Order_ID" in df.columns else df["Order_ID".replace("_", "")].nunique())

print("\n===== CATEGORY PERFORMANCE =====")
category_summary = df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
)

print(category_summary.sort_values("Total_Sales", ascending=False))