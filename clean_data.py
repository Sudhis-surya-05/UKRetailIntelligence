import pandas as pd

# Load data
df = pd.read_csv("sales_data.csv")

# Convert date column
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Remove duplicate records
df = df.drop_duplicates()

# Create date-based features
df["Year"] = df["Order_Date"].dt.year
df["Month"] = df["Order_Date"].dt.month
df["Month_Name"] = df["Order_Date"].dt.month_name()
df["Year_Month"] = df["Order_Date"].dt.to_period("M").astype(str)

# Create business features
df["Gross_Sales"] = df["Quantity"] * df["Unit_Price"]

df["Discount_Amount"] = (
    df["Gross_Sales"] * df["Discount_Pct"] / 100
)

df["Profit_Margin_Pct"] = (
    df["Profit"] / df["Sales"] * 100
).round(2)

# Check data
print("===== CLEANED DATA =====")
print(df.head())

print("\n===== NEW COLUMNS =====")
print(df.columns.tolist())

print("\n===== MONTHLY SALES =====")
monthly_sales = df.groupby("Year_Month")["Sales"].sum()
print(monthly_sales)

# Export cleaned dataset
df.to_csv("clean_sales_data.csv", index=False)

print("\nClean dataset saved successfully!")