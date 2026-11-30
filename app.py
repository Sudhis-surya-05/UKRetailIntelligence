
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="UK Retail Intelligence",
    page_icon="📊",
    layout="wide"
)

# ---------------- DESIGN ----------------
st.markdown("""
<style>
.block-container {
    padding-top: 1.8rem;
    padding-bottom: 2rem;
}
[data-testid="stMetric"] {
    background: #1E293B;
    border: 1px solid #334155;
    padding: 18px;
    border-radius: 12px;
}
[data-testid="stMetricLabel"] {
    color: #CBD5E1;
}
[data-testid="stMetricValue"] {
    color: #F8FAFC;
}
div[data-testid="stSidebar"] {
    background-color: #111827;
}
h1, h2, h3 {
    letter-spacing: -0.5px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    data = pd.read_csv("clean_sales_data.csv")
    data["Order_Date"] = pd.to_datetime(data["Order_Date"])
    return data

df = load_data()

# ---------------- HEADER ----------------
st.title("🇬🇧 UK Retail Intelligence")
st.markdown(
    "Retail performance analytics | Revenue • Profit • Customers • Products"
)

st.divider()

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.title("Dashboard Filters")

regions = st.sidebar.multiselect(
    "Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

categories = st.sidebar.multiselect(
    "Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

min_date = df["Order_Date"].min().date()
max_date = df["Order_Date"].max().date()

date_range = st.sidebar.date_input(
    "Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Handle date selection
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

# ---------------- FILTER DATA ----------------
filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories)) &
    (df["Order_Date"].dt.date >= start_date) &
    (df["Order_Date"].dt.date <= end_date)
].copy()

# ---------------- KPI CALCULATIONS ----------------
revenue = filtered_df["Sales"].sum()
profit = filtered_df["Profit"].sum()
orders = filtered_df["Order_ID"].nunique()
customers = filtered_df["Customer_ID"].nunique()
margin = (profit / revenue * 100) if revenue > 0 else 0

# ---------------- KPI CARDS ----------------
st.subheader("Business Overview")

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric("Revenue", f"£{revenue:,.0f}")
k2.metric("Profit", f"£{profit:,.0f}")
k3.metric("Orders", f"{orders:,}")
k4.metric("Profit Margin", f"{margin:.1f}%")
k5.metric("Customers", f"{customers:,}")

st.divider()

# ---------------- MONTHLY TREND ----------------
monthly = (
    filtered_df.groupby("Year_Month", as_index=False)
    .agg(Revenue=("Sales", "sum"), Profit=("Profit", "sum"))
    .sort_values("Year_Month")
)

st.subheader("Monthly Performance")

fig_monthly = px.line(
    monthly,
    x="Year_Month",
    y="Revenue",
    markers=True,
    title="Monthly Revenue Trend",
    template="plotly_dark"
)

fig_monthly.update_layout(
    height=380,
    margin=dict(l=20, r=20, t=50, b=20),
    xaxis_title="Month",
    yaxis_title="Revenue (£)"
)

st.plotly_chart(fig_monthly, use_container_width=True)

# ---------------- CATEGORY ANALYSIS ----------------
st.subheader("Category & Regional Analysis")

category_summary = (
    filtered_df.groupby("Category", as_index=False)
    .agg(
        Revenue=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Units=("Quantity", "sum")
    )
    .sort_values("Revenue", ascending=False)
)

region_summary = (
    filtered_df.groupby("Region", as_index=False)
    .agg(
        Revenue=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .sort_values("Revenue", ascending=False)
)

col1, col2 = st.columns(2)

with col1:
    fig_category = px.bar(
        category_summary,
        x="Category",
        y="Revenue",
        color="Category",
        title="Revenue by Category",
        template="plotly_dark"
    )
    fig_category.update_layout(height=350)
    st.plotly_chart(fig_category, use_container_width=True)

with col2:
    fig_region = px.bar(
        region_summary,
        x="Region",
        y="Revenue",
        color="Region",
        title="Revenue by Region",
        template="plotly_dark"
    )
    fig_region.update_layout(height=350)
    st.plotly_chart(fig_region, use_container_width=True)

# ---------------- PROFIT ANALYSIS ----------------
col1, col2 = st.columns(2)

with col1:
    fig_profit = px.bar(
        category_summary,
        x="Category",
        y="Profit",
        color="Category",
        title="Profit by Category",
        template="plotly_dark"
    )
    fig_profit.update_layout(height=350)
    st.plotly_chart(fig_profit, use_container_width=True)

with col2:
    fig_margin = px.pie(
        category_summary,
        names="Category",
        values="Profit",
        title="Profit Contribution by Category",
        template="plotly_dark"
    )
    fig_margin.update_layout(height=350)
    st.plotly_chart(fig_margin, use_container_width=True)

# ---------------- TOP PRODUCTS ----------------
st.subheader("Top 10 Products by Revenue")

products = (
    filtered_df.groupby("Product", as_index=False)
    .agg(
        Revenue=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Units_Sold=("Quantity", "sum")
    )
    .sort_values("Revenue", ascending=False)
    .head(10)
)

fig_products = px.bar(
    products.sort_values("Revenue"),
    x="Revenue",
    y="Product",
    orientation="h",
    color="Revenue",
    title="Top 10 Products",
    template="plotly_dark"
)

fig_products.update_layout(height=450)

st.plotly_chart(fig_products, use_container_width=True)

# ---------------- CUSTOMER SEGMENTATION ----------------

st.header("👥 Customer Segmentation (RFM Analysis)")

# Calculate RFM dynamically from dashboard-filtered data
rfm_df = filtered_df.copy()

rfm_df["Order_Date"] = pd.to_datetime(rfm_df["Order_Date"])

reference_date = rfm_df["Order_Date"].max() + pd.Timedelta(days=1)

rfm_df = rfm_df.groupby("Customer_ID").agg(
    Recency=("Order_Date", lambda x: (reference_date - x.max()).days),
    Frequency=("Order_ID", "nunique"),
    Monetary=("Sales", "sum")
).reset_index()

# RFM scoring (1–5)
rfm_df["R_Score"] = (
    6 - rfm_df["Recency"].rank(method="first", ascending=True).apply(
        lambda x: min(5, max(1, int((x - 1) / len(rfm_df) * 5) + 1))
    )
)

rfm_df["F_Score"] = rfm_df["Frequency"].rank(pct=True).apply(
    lambda x: min(5, max(1, int(x * 5)))
)

rfm_df["M_Score"] = rfm_df["Monetary"].rank(pct=True).apply(
    lambda x: min(5, max(1, int(x * 5)))
)

# Segmentation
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

rfm_df["Segment"] = rfm_df.apply(segment_customer, axis=1)

# Customer count by segment
segment_counts = rfm_df["Segment"].value_counts().reset_index()
segment_counts.columns = ["Segment", "Customers"]

# Revenue by segment
segment_revenue = (
    rfm_df.groupby("Segment")["Monetary"]
    .sum()
    .reset_index()
    .sort_values("Monetary", ascending=False)
)

col1, col2 = st.columns(2)

with col1:
    fig_customers = px.bar(
        segment_counts,
        x="Segment",
        y="Customers",
        title="Customer Distribution by Segment",
        color="Segment"
    )
    st.plotly_chart(fig_customers, use_container_width=True)

with col2:
    fig_segment_revenue = px.bar(
        segment_revenue,
        x="Segment",
        y="Monetary",
        title="Revenue by Customer Segment",
        color="Segment"
    )
    fig_segment_revenue.update_layout(
        yaxis_title="Revenue (£)"
    )
    st.plotly_chart(fig_segment_revenue, use_container_width=True)

# Customer segment summary
st.subheader("Segment Summary")

segment_summary = rfm_df.groupby("Segment").agg(
    Customers=("Customer_ID", "count"),
    Total_Revenue=("Monetary", "sum"),
    Avg_Spend=("Monetary", "mean"),
    Avg_Recency=("Recency", "mean"),
    Avg_Frequency=("Frequency", "mean")
).reset_index()

st.dataframe(segment_summary, use_container_width=True)

# ---------------- CUSTOMER ACTION INSIGHTS ----------------

st.subheader("💡 Customer Retention Recommendations")

segment_counts = rfm_df["Segment"].value_counts()

lost_count = segment_counts.get("Lost Customers", 0)
at_risk_count = segment_counts.get("At Risk", 0)
champion_count = segment_counts.get("Champions", 0)
loyal_count = segment_counts.get("Loyal Customers", 0)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Lost Customers", lost_count)
    st.warning(
        "Run win-back campaigns with personalized offers "
        "to encourage inactive customers to return."
    )

with col2:
    st.metric("At-Risk Customers", at_risk_count)
    st.info(
        "Prioritize retention campaigns and identify reasons "
        "for declining customer engagement."
    )

with col3:
    st.metric("Champions", champion_count)
    st.success(
        "Reward loyal high-spending customers through exclusive "
        "offers, early access, and loyalty benefits."
    )

st.markdown("### 📌 Recommended Business Actions")

st.markdown("""
- **Retention:** Target At-Risk customers with personalized campaigns.
- **Win-back:** Offer relevant incentives to Lost Customers.
- **Loyalty:** Reward Champions and Loyal Customers.
- **Growth:** Encourage Regular Customers to make repeat purchases.
- **Revenue:** Analyze purchasing patterns of High Value customers.
""")

# ---------------- REVENUE FORECAST ----------------

st.header("📈 Revenue Forecast & Prediction")

forecast_df = pd.read_csv("forecast_results.csv")

forecast_df["Month"] = pd.to_datetime(forecast_df["Month"])

# Forecast KPIs
col1, col2, col3 = st.columns(3)

col1.metric(
    "Dec 2026 Forecast",
    f"£{forecast_df.iloc[0]['Forecast_Revenue']:,.2f}"
)

col2.metric(
    "Jan 2027 Forecast",
    f"£{forecast_df.iloc[1]['Forecast_Revenue']:,.2f}"
)

col3.metric(
    "Feb 2027 Forecast",
    f"£{forecast_df.iloc[2]['Forecast_Revenue']:,.2f}"
)

# Historical monthly revenue
historical_data = pd.read_csv("clean_sales_data.csv")

historical = historical_data.groupby("Year_Month")["Sales"].sum().reset_index()

historical["Month"] = pd.to_datetime(historical["Year_Month"])

historical = historical.sort_values("Month")

# Forecast chart
fig_forecast = go.Figure()

fig_forecast.add_trace(go.Scatter(
    x=historical["Month"],
    y=historical["Sales"],
    mode="lines+markers",
    name="Historical Revenue"
))

fig_forecast.add_trace(go.Scatter(
    x=forecast_df["Month"],
    y=forecast_df["Forecast_Revenue"],
    mode="lines+markers",
    name="Forecast Revenue",
    line=dict(dash="dash")
))

fig_forecast.update_layout(
    title="Historical Revenue vs Predicted Revenue",
    xaxis_title="Month",
    yaxis_title="Revenue (£)",
    template="plotly_dark",
    hovermode="x unified"
)

st.plotly_chart(fig_forecast, use_container_width=True)

# Model performance
st.subheader("🤖 Forecast Model Performance")

c1, c2 = st.columns(2)

c1.metric("Random Forest MAE", "£874.75")

c2.metric("Baseline MAE", "£1,112.35")

st.info(
    "The Random Forest model reduced MAE by approximately 21.4% "
    "compared with the baseline model during the test period."
)

st.caption(
    "Forecasts are generated from synthetic data. "
    "Validation uses only 4 test months and should not be considered "
    "a reliable real-world business forecast."
)

# ---------------- DATA TABLE ----------------
st.subheader("Detailed Sales Data")

with st.expander("View Dataset"):
    st.dataframe(filtered_df, use_container_width=True)

# ---------------- DOWNLOAD ----------------
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Filtered Data",
    data=csv_data,
    file_name="uk_retail_filtered_data.csv",
    mime="text/csv"
)

st.caption("UK Retail Intelligence | Portfolio Analytics Project")

# ---------------- EXPORT CUSTOMER SEGMENTS ----------------

st.subheader("📥 Export Customer Segmentation")

csv_rfm = rfm_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Customer RFM Data",
    data=csv_rfm,
    file_name="customer_segmentation_export.csv",
    mime="text/csv"
)
