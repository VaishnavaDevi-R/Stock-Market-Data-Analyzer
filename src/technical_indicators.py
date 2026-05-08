import pandas as pd

def add_technical_indicators(data):
    print("\n📊 Calculating technical indicators...")

    # Daily Returns
    data['Daily_Return'] = data['Close'].pct_change()

    # Moving Averages
    data['SMA_20'] = data['Close'].rolling(window=20).mean()
    data['SMA_50'] = data['Close'].rolling(window=50).mean()

    # Volatility
    data['Volatility'] = data['Daily_Return'].rolling(window=20).std()

    # RSI Calculation
    delta = data['Close'].diff()

    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(window=14).mean()
    avg_loss = loss.rolling(window=14).mean()

    rs = avg_gain / avg_loss

    data['RSI'] = 100 - (100 / (1 + rs))

    # MACD Calculation
    ema12 = data['Close'].ewm(span=12, adjust=False).mean()
    ema26 = data['Close'].ewm(span=26, adjust=False).mean()

    data['MACD'] = ema12 - ema26

    # Save Updated Processed Data
    data.to_csv("data/processed/cleaned_stock_data.csv", index=False)

    print("✅ Technical indicators added successfully.")

    return data