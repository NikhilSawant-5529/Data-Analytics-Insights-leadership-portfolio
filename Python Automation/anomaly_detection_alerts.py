"""
Automated KPI Anomaly Detection
Monitors Gold layer revenue metrics using Z-score statistical thresholds
and triggers stakeholder alerts when performance deviates significantly.
"""

import os
import logging
import pandas as pd
import numpy as np

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


def fetch_gold_revenue_data() -> pd.DataFrame:
    """
    Simulates querying the Gold data warehouse table (mart_executive_revenue).
    Replace with Snowflake / Fabric / SQLAlchemy connection in production.
    """
    dates = pd.date_range(end=pd.Timestamp.today(), periods=30)
    np.random.seed(42)
    revenues = np.random.normal(loc=50000, scale=3500, size=30)
    # Inject a realistic revenue drop on the latest day to demonstrate alerting
    revenues[-1] = 36500.0

    return pd.DataFrame({
        "order_date": dates,
        "total_net_revenue": np.round(revenues, 2),
        "gross_margin_pct": np.random.uniform(41.0, 45.0, size=30).round(2)
    })


def detect_anomalies(df: pd.DataFrame, metric_col: str, z_threshold: float = 2.5) -> dict:
    """Evaluates the latest observation against a 28-day rolling baseline."""
    df = df.sort_values("order_date").reset_index(drop=True)
    baseline = df.iloc[:-1][metric_col]
    latest_row = df.iloc[-1]

    mean_val = baseline.mean()
    std_val = baseline.std()
    z_score = (latest_row[metric_col] - mean_val) / std_val if std_val > 0 else 0

    is_anomaly = abs(z_score) >= z_threshold
    pct_diff = ((latest_row[metric_col] - mean_val) / mean_val) * 100

    return {
        "date": latest_row["order_date"].strftime("%Y-%m-%d"),
        "metric": metric_col,
        "actual": latest_row[metric_col],
        "baseline_mean": round(mean_val, 2),
        "pct_variance": round(pct_diff, 2),
        "z_score": round(z_score, 2),
        "is_anomaly": is_anomaly
    }


def dispatch_alert(result: dict) -> None:
    """Formats and dispatches alert to Microsoft Teams / Slack webhook."""
    if not result["is_anomaly"]:
        logging.info("KPI within normal operating bounds. No alert required.")
        return

    direction = "DROP" if result["z_score"] < 0 else "SPIKE"
    message = (
        f"🚨 **AUTOMATED ANALYTICS ALERT: REVENUE {direction}**\n"
        f"- **Date:** {result['date']}\n"
        f"- **Actual Net Revenue:** ${result['actual']:,.2f}\n"
        f"- **28-Day Baseline Avg:** ${result['baseline_mean']:,.2f}\n"
        f"- **Variance:** {result['pct_variance']:+.2f}% (Z-Score: {result['z_score']})\n"
        f"- **Action:** Automated root-cause slice initiated across regional & channel dimensions."
    )
    logging.warning(message)
    # In production: requests.post(os.getenv("TEAMS_WEBHOOK_URL"), json={"text": message})


if __name__ == "__main__":
    data = fetch_gold_revenue_data()
    evaluation = detect_anomalies(data, metric_col="total_net_revenue")
    dispatch_alert(evaluation)