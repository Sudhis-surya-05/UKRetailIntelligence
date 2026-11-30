
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor

# Load data
df = pd.read_csv("clean_sales_data.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Aggregate monthly revenue
monthly = (
    df.groupby("Year_Month")["Sales"]
    .sum()
    .reset_index()
)

monthly.columns = ["Month", "Revenue"]
monthly["Month"] = pd.to_datetime(monthly["Month"])

monthly = monthly.sort_values("Month").reset_index(drop=True)

# Create time features
monthly["Month_Number"] = monthly["Month"].dt.month
monthly["Time_Index"] = np.arange(len(monthly))

# Lag features
monthly["Lag_1"] = monthly["Revenue"].shift(1)
monthly["Lag_2"] = monthly["Revenue"].shift(2)
monthly["Lag_3"] = monthly["Revenue"].shift(3)

monthly["Rolling_Mean_3"] = monthly["Revenue"].shift(1).rolling(3).mean()

# Prepare training data
features = [
    "Month_Number",
    "Time_Index",
    "Lag_1",
    "Lag_2",
    "Lag_3",
    "Rolling_Mean_3"
]

model_data = monthly.dropna().copy()

X = model_data[features]
y = model_data["Revenue"]

from sklearn.metrics import mean_absolute_error

# Time-based validation
split_index = int(len(model_data) * 0.8)

train_data = model_data.iloc[:split_index]
test_data = model_data.iloc[split_index:]

validation_model = RandomForestRegressor(
    n_estimators=200,
    max_depth=4,
    random_state=42
)

validation_model.fit(train_data[features], train_data["Revenue"])

predictions = validation_model.predict(test_data[features])

mae = mean_absolute_error(test_data["Revenue"], predictions)

baseline_predictions = test_data["Lag_1"]
baseline_mae = mean_absolute_error(test_data["Revenue"], baseline_predictions)

print("Baseline MAE: £", round(baseline_mae, 2))
print("Random Forest MAE: £", round(mae, 2))

print("\n===== MODEL EVALUATION =====")
print("Test Months:", len(test_data))
print("Mean Absolute Error: £", round(mae, 2))

# Train model
model = RandomForestRegressor(
    n_estimators=200,
    max_depth=4,
    random_state=42
)

model.fit(X, y)

# Forecast next 3 months
history = monthly["Revenue"].tolist()
last_month = monthly["Month"].iloc[-1]

forecast_results = []

for i in range(1, 4):

    future_month = last_month + pd.DateOffset(months=i)

    lag_1 = history[-1]
    lag_2 = history[-2]
    lag_3 = history[-3]

    rolling_mean = np.mean(history[-3:])

    time_index = len(monthly) + i - 1

    input_data = pd.DataFrame([{
        "Month_Number": future_month.month,
        "Time_Index": time_index,
        "Lag_1": lag_1,
        "Lag_2": lag_2,
        "Lag_3": lag_3,
        "Rolling_Mean_3": rolling_mean
    }])

    predicted_revenue = model.predict(input_data[features])[0]

    predicted_revenue = max(0, predicted_revenue)

    forecast_results.append({
        "Month": future_month.strftime("%Y-%m"),
        "Forecast_Revenue": round(predicted_revenue, 2)
    })

    # Append prediction to history for recursive forecasting
    history.append(predicted_revenue)

# Display results
forecast_df = pd.DataFrame(forecast_results)

print("\n===== HISTORICAL MONTHLY REVENUE =====")
print(monthly[["Month", "Revenue"]].tail(6))

print("\n===== NEXT 3 MONTHS FORECAST =====")
print(forecast_df)

# Save forecast
forecast_df.to_csv("forecast_results.csv", index=False)

print("\nForecast saved to forecast_results.csv")
