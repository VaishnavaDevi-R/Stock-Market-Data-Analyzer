def analyze_stock_data(data):
    print("\n📈 Performing stock analysis...")

    highest_price = data['High'].max()
    lowest_price = data['Low'].min()

    average_return = data['Daily_Return'].mean()

    volatility = data['Volatility'].mean()

    latest_close = data['Close'].iloc[-1]

    trend = "Bullish 📈" if data['SMA_20'].iloc[-1] > data['SMA_50'].iloc[-1] else "Bearish 📉"

    results = {
        "Highest Price": highest_price,
        "Lowest Price": lowest_price,
        "Average Daily Return": average_return,
        "Average Volatility": volatility,
        "Latest Closing Price": latest_close,
        "Market Trend": trend
    }

    return results