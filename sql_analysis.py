import pandas as pd
import sqlite3

# Load cleaned dataset
df = pd.read_csv("clean_sales_data.csv")

# Create database
conn = sqlite3.connect("retail.db")

# Store dataset in SQL table
df.to_sql("sales", conn, if_exists="replace", index=False)

print("Database created successfully!")

# 1. Business Overview
query1 = """
SELECT
    ROUND(SUM(Sales), 2) AS Total_Revenue,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    COUNT(Order_ID) AS Total_Orders
FROM sales;
"""

print("\n--- BUSINESS OVERVIEW ---")
print(pd.read_sql_query(query1, conn))

# 2. Category Performance
query2 = """
SELECT
    Category,
    ROUND(SUM(Sales), 2) AS Revenue,
    ROUND(SUM(Profit), 2) AS Profit,
    SUM(Quantity) AS Units_Sold
FROM sales
GROUP BY Category
ORDER BY Revenue DESC;
"""

print("\n--- CATEGORY PERFORMANCE ---")
print(pd.read_sql_query(query2, conn))

# 3. Regional Performance
query3 = """
SELECT
    Region,
    ROUND(SUM(Sales), 2) AS Revenue,
    ROUND(SUM(Profit), 2) AS Profit,
    COUNT(Order_ID) AS Orders
FROM sales
GROUP BY Region
ORDER BY Revenue DESC;
"""

print("\n--- REGION PERFORMANCE ---")
print(pd.read_sql_query(query3, conn))

query4 = """
SELECT
    Product,
    SUM(Quantity) AS Units_Sold,
    ROUND(SUM(Sales), 2) AS Revenue,
    ROUND(SUM(Profit), 2) AS Profit
FROM sales
GROUP BY Product
ORDER BY Revenue DESC
LIMIT 10;
"""

print("\n--- TOP 10 PRODUCTS ---")
print(pd.read_sql_query(query4, conn))

query5 = """
SELECT
    Year_Month,
    ROUND(SUM(Sales), 2) AS Monthly_Revenue,
    ROUND(
        (SUM(Sales) - LAG(SUM(Sales)) OVER (ORDER BY Year_Month))
        * 100.0
        / LAG(SUM(Sales)) OVER (ORDER BY Year_Month),
        2
    ) AS Growth_Percentage
FROM sales
GROUP BY Year_Month
ORDER BY Year_Month;
"""

print("\n--- MONTHLY REVENUE & GROWTH ---")
print(pd.read_sql_query(query5, conn))

query6 = """
SELECT
    Customer_ID,
    COUNT(Order_ID) AS Orders,
    ROUND(SUM(Sales), 2) AS Total_Spent,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Customer_ID
ORDER BY Total_Spent DESC
LIMIT 10;
"""

print("\n--- TOP 10 CUSTOMERS ---")
print(pd.read_sql_query(query6, conn))



conn.close()

print("\nSQL analysis completed successfully!")