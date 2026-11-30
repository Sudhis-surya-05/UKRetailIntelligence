# 🇬🇧 UK Retail Intelligence & Analytics Platform

An interactive business intelligence platform built with Python to analyze retail sales, customer behavior, profitability, and revenue trends. The project combines data analytics, SQL, machine learning forecasting, and customer segmentation into a single Streamlit dashboard.

> **Disclaimer:** This project uses synthetic retail data for educational and portfolio demonstration purposes. It does not represent actual UK retail market performance.

## 🚀 Project Features

- **Sales Performance Analytics** — Revenue, profit, orders, customers, and profit margins.
- **Interactive Dashboard** — Filter data by region, product category, and date.
- **Regional Analysis** — Compare sales performance across UK regions.
- **Product Analysis** — Identify top-performing products by revenue.
- **Profitability Analysis** — Analyze profit by category and contribution.
- **Revenue Forecasting** — Predict upcoming monthly revenue using Random Forest.
- **Model Evaluation** — Compare model MAE against a baseline forecasting method.
- **Customer Segmentation** — RFM-based segmentation of customers.
- **Customer Retention Insights** — Identify champions, loyal, high-value, at-risk, and lost customers.
- **Data Export** — Download filtered sales data and customer segmentation results.

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- SQL
- SQLite
- Streamlit
- Plotly
- Scikit-learn
- Random Forest Regression

## 📊 Analytics Modules

### 1. Sales Analytics
- Total revenue
- Total profit
- Order count
- Customer count
- Profit margin
- Monthly revenue trends

### 2. Product & Regional Analytics
- Revenue by category
- Profit by category
- Regional sales comparisons
- Top 10 products
- Category contribution analysis

### 3. Revenue Forecasting
A Random Forest regression model is used to forecast monthly revenue using historical time-series features, including lag values and rolling averages.

**Model evaluation:**

| Model | MAE |
|---|---:|
| Random Forest | £874.75 |
| Baseline | £1,112.35 |

The Random Forest demonstrated approximately 21.4% lower MAE than the baseline during the test period.

*Evaluation is based on a small synthetic dataset and only four test months. Results are not statistically reliable for real-world forecasting.*

### 4. Customer Segmentation (RFM)

Customers are segmented using:

- **Recency** — How recently a customer purchased
- **Frequency** — How often a customer purchased
- **Monetary** — How much a customer spent

Segments include:

- Champions
- Loyal Customers
- High Value
- Regular Customers
- At Risk
- Lost Customers

The dashboard provides customer distribution, segment revenue, summary metrics, and retention recommendations.

## 📁 Project Structure

```text
UKRetailIntelligence/
│
├── app.py
├── analysis.py
├── clean_data.py
├── sql_analysis.py
├── forecast.py
├── customer_segmentation.py
│
├── sales_data.csv
├── clean_sales_data.csv
├── forecast_results.csv
├── customer_rfm.csv
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/UKRetailIntelligence.git
cd UKRetailIntelligence
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows:**

```powershell
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

## 🧠 Machine Learning

**Algorithm:** Random Forest Regressor

**Forecasting features:**
- Time index
- Month number
- Lagged revenue
- Rolling mean

**Evaluation metric:** Mean Absolute Error (MAE)

## 📌 Skills Demonstrated

- Exploratory Data Analysis (EDA)
- Data Cleaning & Feature Engineering
- SQL Analytics
- Business KPI Development
- Data Visualization
- Machine Learning
- Time-Series Forecasting
- Customer Segmentation
- Business Recommendations
- Dashboard Development

## 👨‍💻 Author

**Sudhis Surya K**

AI & Data Science | Data Analytics | Machine Learning

---

*Built as a practical portfolio project to demonstrate end-to-end data analytics and business intelligence workflows.*
