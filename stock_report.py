"""
Automated Daily Stock Report
------------------------------
Pulls recent stock price data for a set of companies, calculates
useful metrics (daily change, weekly trend, moving average), builds
a chart, and saves everything into a timestamped Excel report.

Run manually with: python stock_report.py
Or schedule it to run automatically every day (see README for setup).
"""

import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import os

# ------------------------------------------------------------------
# CONFIG: Edit this list to track whichever companies you're interested in
# ------------------------------------------------------------------
TICKERS = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"]

OUTPUT_FOLDER = "reports"


def fetch_stock_data(ticker):
    """Pull the last 30 days of price history for one ticker."""
    stock = yf.Ticker(ticker)
    history = stock.history(period="1mo")
    return history


def calculate_metrics(history, ticker):
    """Calculate daily change, 7-day moving average, and weekly trend."""
    if history.empty:
        return None

    latest_close = history["Close"].iloc[-1]
    previous_close = history["Close"].iloc[-2] if len(history) > 1 else latest_close
    daily_change_pct = ((latest_close - previous_close) / previous_close) * 100

    seven_day_avg = history["Close"].tail(7).mean()

    week_ago_close = history["Close"].iloc[-6] if len(history) > 6 else history["Close"].iloc[0]
    weekly_trend_pct = ((latest_close - week_ago_close) / week_ago_close) * 100

    return {
        "Ticker": ticker,
        "Latest Close": round(latest_close, 2),
        "Daily Change (%)": round(daily_change_pct, 2),
        "7-Day Avg Close": round(seven_day_avg, 2),
        "Weekly Trend (%)": round(weekly_trend_pct, 2),
    }


def build_chart(all_histories, output_path):
    """Plot closing price trends for all tickers on one chart."""
    plt.figure(figsize=(10, 6))
    for ticker, history in all_histories.items():
        if not history.empty:
            plt.plot(history.index, history["Close"], label=ticker, linewidth=2)

    plt.title("30-Day Closing Price Trend", fontsize=14, fontweight="bold")
    plt.xlabel("Date")
    plt.ylabel("Closing Price (USD)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def main():
    print("Fetching stock data...")

    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    today_str = datetime.now().strftime("%Y-%m-%d")
    metrics_list = []
    all_histories = {}

    for ticker in TICKERS:
        print(f"  Pulling {ticker}...")
        history = fetch_stock_data(ticker)
        all_histories[ticker] = history

        metrics = calculate_metrics(history, ticker)
        if metrics:
            metrics_list.append(metrics)

    # Build the summary table
    summary_df = pd.DataFrame(metrics_list)

    # Save the chart
    chart_path = os.path.join(OUTPUT_FOLDER, f"stock_trend_{today_str}.png")
    build_chart(all_histories, chart_path)

    # Save the Excel report
    excel_path = os.path.join(OUTPUT_FOLDER, f"stock_report_{today_str}.xlsx")
    summary_df.to_excel(excel_path, index=False, sheet_name="Summary")

    print(f"\nDone! Report saved to: {excel_path}")
    print(f"Chart saved to: {chart_path}")
    print("\n--- Summary ---")
    print(summary_df.to_string(index=False))


if __name__ == "__main__":
    main()
