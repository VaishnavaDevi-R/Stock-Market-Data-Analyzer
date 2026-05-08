import matplotlib.pyplot as plt
import os

def create_visualizations(data, ticker):
    print("\n📊 Generating charts...")

    os.makedirs("outputs/charts", exist_ok=True)

    # Closing Price Chart
    plt.figure(figsize=(12, 6))
    plt.plot(data['Date'], data['Close'])
    plt.title(f"{ticker} Closing Price")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.grid(True)
    plt.savefig("outputs/charts/closing_price_chart.png")
    plt.close()

    # Moving Average Chart
    plt.figure(figsize=(12, 6))
    plt.plot(data['Date'], data['Close'], label='Close Price')
    plt.plot(data['Date'], data['SMA_20'], label='SMA 20')
    plt.plot(data['Date'], data['SMA_50'], label='SMA 50')

    plt.title(f"{ticker} Moving Averages")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.grid(True)

    plt.savefig("outputs/charts/moving_average_chart.png")
    plt.close()

    # RSI Chart
    plt.figure(figsize=(12, 6))
    plt.plot(data['Date'], data['RSI'])

    plt.axhline(70, linestyle='--')
    plt.axhline(30, linestyle='--')

    plt.title(f"{ticker} RSI")
    plt.xlabel("Date")
    plt.ylabel("RSI")

    plt.grid(True)

    plt.savefig("outputs/charts/rsi_chart.png")
    plt.close()

    # MACD Chart
    plt.figure(figsize=(12, 6))
    plt.plot(data['Date'], data['MACD'])

    plt.title(f"{ticker} MACD")
    plt.xlabel("Date")
    plt.ylabel("MACD")

    plt.grid(True)

    plt.savefig("outputs/charts/macd_chart.png")
    plt.close()

    # Daily Returns Distribution
    plt.figure(figsize=(12, 6))
    plt.hist(data['Daily_Return'].dropna(), bins=50)

    plt.title(f"{ticker} Daily Returns Distribution")
    plt.xlabel("Returns")
    plt.ylabel("Frequency")

    plt.savefig("outputs/charts/returns_distribution.png")
    plt.close()

    print("✅ Charts saved successfully.")