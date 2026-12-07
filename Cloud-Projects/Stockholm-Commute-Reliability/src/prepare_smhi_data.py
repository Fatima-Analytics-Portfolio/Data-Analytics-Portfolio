import json
from pathlib import Path

import pandas as pd

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

TEMPERATURE_FILE = RAW_DIR / "smhi_temperature_latest-months.json"
PRECIPITATION_FILE = RAW_DIR / "smhi_precipitation_latest-months.json"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def load_smhi_data(file_path):
    with file_path.open(encoding="utf-8") as file:
        data = json.load(file)

    measurements = data.get("value", [])

    df = pd.DataFrame(measurements)

    if df.empty:
        raise ValueError(f"No measurements found in {file_path}")

    df["timestamp"] = pd.to_numeric(df["date"], errors="coerce")
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    df = df.dropna(subset=["timestamp"])
    df["timestamp"] = pd.to_datetime(
        df["timestamp"], unit="ms", utc=True
    )

    if df["timestamp"].duplicated().any():
        raise ValueError(f"Duplicate timestamps found in {file_path}")

    return df[["timestamp", "value", "quality"]]


temperature = load_smhi_data(TEMPERATURE_FILE)
precipitation = load_smhi_data(PRECIPITATION_FILE)

temperature = temperature.rename(
    columns={
        "value": "temperature_c",
        "quality": "temperature_quality",
    }
)

precipitation = precipitation.rename(
    columns={
        "value": "precipitation_mm",
        "quality": "precipitation_quality",
    }
)

# Keep every temperature timestamp and match precipitation by timestamp.
weather = temperature.merge(
    precipitation,
    on="timestamp",
    how="left",
    validate="one_to_one",
)

unmatched_temperature = weather[
    weather["precipitation_mm"].isna()
].copy()

weather.to_csv(
    PROCESSED_DIR / "smhi_weather_hourly.csv",
    index=False,
)

unmatched_temperature.to_csv(
    PROCESSED_DIR / "smhi_temperature_unmatched.csv",
    index=False,
)

print(f"Temperature records: {len(temperature)}")
print(f"Precipitation records: {len(precipitation)}")
print(f"Joined weather records: {len(weather)}")
print(f"Rows without precipitation match: {len(unmatched_temperature)}")
print(f"Output: {PROCESSED_DIR / 'smhi_weather_hourly.csv'}")
print(
    "Unmatched output: "
    f"{PROCESSED_DIR / 'smhi_temperature_unmatched.csv'}"
)

print("\nPreview:")
print(weather.head().to_string(index=False))