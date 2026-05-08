from src.data_fetch import fetch_stock_data
from src.data_cleaning import clean_data
from src.technical_indicators import add_technical_indicators
from src.analysis import analyze_stock_data
from src.visualization import create_visualizations
from src.report_generator import generate_report
from src.backtesting import sma_backtesting_strategy

def main():
    print("=" * 50)
    print("📈 STOCK MARKET DATA ANALYZER")
    print("=" * 50)

    ticker = input("Enter Stock Ticker (Example: AAPL, TSLA, MSFT): ").upper()

    # Step 1: Fetch Data
    raw_data = fetch_stock_data(ticker)

    # Step 2: Clean Data
    cleaned_data = clean_data(raw_data)

    # Step 3: Add Technical Indicators
    processed_data = add_technical_indicators(cleaned_data)

    # Step 4: Analyze Data
    analysis_results = analyze_stock_data(processed_data)

    # Step 5: Create Visualizations
    create_visualizations(processed_data, ticker)

    # Step 6: Generate Report
    generate_report(ticker, analysis_results)
    # Step 7: Backtesting Strategy
    processed_data = sma_backtesting_strategy(processed_data)


    print("\n✅ Analysis Completed Successfully!")
    print("📁 Check outputs folder for charts and reports.")

if __name__ == "__main__":
    main()