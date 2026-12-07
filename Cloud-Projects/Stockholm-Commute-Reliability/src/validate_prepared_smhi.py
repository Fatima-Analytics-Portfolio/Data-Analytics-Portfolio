from pathlib import Path

import pandas as pd

FILE_PATH = Path("data/processed/smhi_weather_hourly.csv")

df = pd.read_csv(FILE_PATH, parse_dates=["timestamp"])

print("=== PREPARED SMHI DATA VALIDATION ===")
print(f"Total rows: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print(f"Duplicate timestamps: {df['timestamp'].duplicated().sum()}")
print(f"Missing temperature: {df['temperature_c'].isna().sum()}")
print(f"Missing precipitation: {df['precipitation_mm'].isna().sum()}")

print("\n=== TEMPERATURE SUMMARY ===")
print(df["temperature_c"].describe().round(2).to_string())

print("\n=== PRECIPITATION SUMMARY ===")
print(df["precipitation_mm"].describe().round(2).to_string())

print("\n=== QUALITY COUNTS ===")
print("\nTemperature quality:")
print(df["temperature_quality"].value_counts(dropna=False).to_string())

print("\nPrecipitation quality:")
print(df["precipitation_quality"].value_counts(dropna=False).to_string())

print("\n=== DATE RANGE ===")
print(f"First: {df['timestamp'].min()}")
print(f"Last: {df['timestamp'].max()}")

print("\nValidation completed.")