import pandas as pd
import os

def clean_data(data):
    print("\n🧹 Cleaning data...")

    # Remove missing values
    data.dropna(inplace=True)

    # Remove duplicates
    data.drop_duplicates(inplace=True)

    # Convert Date column
    data['Date'] = pd.to_datetime(data['Date'])

    # Create processed folder
    os.makedirs("data/processed", exist_ok=True)

    # Save cleaned data
    data.to_csv("data/processed/cleaned_stock_data.csv", index=False)

    print("✅ Cleaned data saved.")

    return data