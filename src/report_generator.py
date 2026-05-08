import os

def generate_report(ticker, analysis_results):
    print("\n📝 Generating report...")

    os.makedirs("outputs/reports", exist_ok=True)

    report_path = "outputs/reports/stock_summary.txt"

    with open(report_path, "w", encoding="utf-8") as file:
        file.write("=" * 50 + "\n")
        file.write("STOCK MARKET ANALYSIS REPORT\n")
        file.write("=" * 50 + "\n\n")

        file.write(f"Stock Ticker: {ticker}\n\n")

        for key, value in analysis_results.items():
            file.write(f"{key}: {value}\n")

        file.write("\n")
        file.write("DISCLAIMER:\n")
        file.write(
            "This project is for educational purposes only and does not provide financial advice.\n"
        )

    print(f"✅ Report saved to {report_path}")