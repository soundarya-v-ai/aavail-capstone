import os
import json
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error


def fetch_data(data_dir="cs-train"):
    """Load and concatenate invoice JSON files into a DataFrame."""
    frames = []
    if not os.path.isdir(data_dir):
        return pd.DataFrame()
    for fname in sorted(os.listdir(data_dir)):
        if fname.endswith(".json"):
            with open(os.path.join(data_dir, fname), "r", encoding="utf-8") as f:
                frames.append(pd.DataFrame(json.load(f)))
    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True)


def prepare_daily_revenue(df):
    """Aggregate invoice data to daily revenue."""
    df["invoice_date"] = pd.to_datetime(df[["year", "month", "day"]])
    daily = df.groupby("invoice_date", as_index=False)["price"].sum()
    daily.rename(columns={"price": "revenue"}, inplace=True)
    daily["day_index"] = np.arange(len(daily))
    return daily


def train_and_evaluate(daily_df):
    """Train a baseline regression model on daily revenue."""
    X = daily_df[["day_index"]]
    y = daily_df["revenue"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    rmse = float(np.sqrt(mean_squared_error(y_test, preds)))
    return model, rmse


def predict_revenue(model, day_index):
    """Return a single revenue forecast for the given day index."""
    return float(model.predict([[day_index]])[0])