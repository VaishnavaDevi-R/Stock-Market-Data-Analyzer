import yfinance as yf
import pandas as pd
import os

def fetch_stock_data(ticker):
    print(f"\n📥 Downloading stock data for {ticker}...")

    data = yf.download(ticker, period="2y")

    # Reset index
    data.reset_index(inplace=True)

    # Create folder if not exists
    os.makedirs("data/raw", exist_ok=True)

    # Save raw data
    file_path = f"data/raw/{ticker}_stock_data.csv"
    data.to_csv(file_path, index=False)

    print(f"✅ Raw data saved to {file_path}")

    return data