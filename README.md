# Automated Daily Stock Report

A Python script that automatically pulls live stock price data, calculates key metrics, generates a trend chart, and saves a timestamped Excel report — scheduled to run daily with zero manual effort.

---

## Problem

Manually checking and logging stock performance every day is repetitive and easy to forget. This script automates the entire process: pull data, calculate metrics, build a report, save it — running on a schedule without any manual steps.

## What it does

1. Pulls the last 30 days of price history for 5 companies (Apple, Microsoft, Google, Amazon, Tesla) via the Yahoo Finance API
2. Calculates for each company:
   - Latest closing price
   - Daily % change
   - 7-day moving average
   - Weekly % trend
3. Generates a line chart comparing all 5 companies' price trends
4. Saves a timestamped Excel report and chart image to a `reports/` folder
5. Runs automatically every day via Windows Task Scheduler — no manual execution needed

## Tech Stack

- **Python** — core scripting
- **yfinance** — free live stock market data (no API key required)
- **pandas** — data organization and calculations
- **matplotlib** — chart generation
- **openpyxl** — Excel report output
- **Windows Task Scheduler** — daily automated execution

## Sample Output

Running the script produces a summary like:

| Ticker | Latest Close | Daily Change (%) | 7-Day Avg Close | Weekly Trend (%) |
|---|---|---|---|---|
| AAPL | 333.74 | 0.14 | 322.60 | 5.84 |
| MSFT | 393.82 | -1.82 | 390.85 | 2.26 |
| GOOGL | 346.77 | -2.17 | 357.18 | -2.91 |
| AMZN | 247.23 | -1.06 | 248.47 | 0.77 |
| TSLA | 380.84 | -2.61 | 395.94 | -6.60 |

## How to run it yourself

1. Install dependencies:
   ```
   pip install yfinance pandas matplotlib openpyxl
   ```
2. Run the script:
   ```
   python stock_report.py
   ```
3. Check the `reports/` folder for the generated Excel file and chart

## Automating it (optional)

The script can be scheduled to run daily using Windows Task Scheduler (or `cron` on Mac/Linux), so reports generate automatically every morning without any manual steps.

## What I learned

- Pulling live data from a financial API in Python
- Structuring a script into clean, reusable functions (fetch → calculate → visualize → save)
- Generating both Excel reports and chart images programmatically
- Setting up real task automation using Windows Task Scheduler, including debugging why a scheduled task wasn't executing as expected
