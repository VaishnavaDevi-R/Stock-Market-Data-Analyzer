import pandas as pd

def sma_backtesting_strategy(data):
    print("\n📈 Running SMA Backtesting Strategy...")

    # Create Signals
    data['Signal'] = 0

    # Buy signal when SMA 20 > SMA 50
    data.loc[data['SMA_20'] > data['SMA_50'], 'Signal'] = 1

    # Sell signal when SMA 20 < SMA 50
    data.loc[data['SMA_20'] < data['SMA_50'], 'Signal'] = -1

    # Daily Strategy Returns
    data['Strategy_Return'] = data['Daily_Return'] * data['Signal'].shift(1)

    # Cumulative Returns
    data['Cumulative_Market_Return'] = (1 + data['Daily_Return']).cumprod()

    data['Cumulative_Strategy_Return'] = (1 + data['Strategy_Return']).cumprod()

    # Performance Metrics
    total_strategy_return = data['Cumulative_Strategy_Return'].iloc[-1] - 1

    total_market_return = data['Cumulative_Market_Return'].iloc[-1] - 1

    print(f"\n📊 Total Market Return: {total_market_return:.2%}")
    print(f"📊 Total Strategy Return: {total_strategy_return:.2%}")

    return data