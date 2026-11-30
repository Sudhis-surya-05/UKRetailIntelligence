import pandas as pd

# Load dataset
df = pd.read_csv("clean_sales_data.csv")

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Reference date
reference_date = df["Order_Date"].max() + pd.Timedelta(days=1)

# Calculate RFM metrics
rfm = df.groupby("Customer_ID").agg(
    Recency=("Order_Date", lambda x: (reference_date - x.max()).days),
    Frequency=("Order_ID", "nunique"),
    Monetary=("Sales", "sum")
).reset_index()

# Create RFM scores (1-5)
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Customer segmentation
def segment_customer(row):

    if row["R_Score"] >= 4 and row["F_Score"] >= 4 and row["M_Score"] >= 4:
        return "Champions"

    elif row["F_Score"] >= 4:
        return "Loyal Customers"

    elif row["R_Score"] <= 2 and row["F_Score"] >= 3:
        return "At Risk"

    elif row["R_Score"] <= 2 and row["F_Score"] <= 2:
        return "Lost Customers"

    elif row["M_Score"] >= 4:
        return "High Value"

    else:
        return "Regular Customers"

rfm["Segment"] = rfm.apply(segment_customer, axis=1)

# Save results
rfm.to_csv("customer_rfm.csv", index=False)

# Summary
print("\n===== CUSTOMER RFM ANALYSIS =====")
print(f"Total Customers: {len(rfm)}")

print("\n===== CUSTOMER SEGMENTS =====")
print(rfm["Segment"].value_counts())

print("\n===== SEGMENT REVENUE =====")
print(
    rfm.groupby("Segment")["Monetary"]
    .sum()
    .sort_values(ascending=False)
)

print("\n===== TOP 10 CUSTOMERS =====")
print(
    rfm.sort_values("Monetary", ascending=False)
    .head(10)
    .to_string(index=False)
)

print("\nRFM analysis completed!")
print("Saved: customer_rfm.csv")