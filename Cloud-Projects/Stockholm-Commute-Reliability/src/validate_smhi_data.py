import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

DATA_DIR = Path("data/raw")

FILES = {
    "temperature": DATA_DIR / "smhi_temperature_latest-months.json",
    "precipitation": DATA_DIR / "smhi_precipitation_latest-months.json",
}

datasets = {}
all_timestamps = {}

for name, file_path in FILES.items():
    print(f"\n=== {name.upper()} DATA QUALITY ===")

    with file_path.open(encoding="utf-8") as file:
        data = json.load(file)

    measurements = data.get("value", [])
    datasets[name] = measurements

    timestamps = []
    qualities = Counter()
    missing_values = 0
    invalid_dates = 0

    for item in measurements:
        value = item.get("value")
        date = item.get("date")
        quality = item.get("quality")

        if value is None or value == "":
            missing_values += 1

        if quality is not None:
            qualities[str(quality)] += 1
        else:
            qualities["MISSING"] += 1

        try:
            timestamp = int(date)
            timestamps.append(timestamp)
        except (TypeError, ValueError):
            invalid_dates += 1

    all_timestamps[name] = set(timestamps)

    print(f"Total measurements: {len(measurements)}")
    print(f"Valid timestamps: {len(timestamps)}")
    print(f"Unique timestamps: {len(set(timestamps))}")
    print(f"Missing values: {missing_values}")
    print(f"Invalid dates: {invalid_dates}")
    print(f"Quality distribution: {dict(qualities)}")

    if timestamps:
        first = datetime.fromtimestamp(
            min(timestamps) / 1000, tz=timezone.utc
        )
        last = datetime.fromtimestamp(
            max(timestamps) / 1000, tz=timezone.utc
        )

        print(f"First timestamp (UTC): {first.isoformat()}")
        print(f"Last timestamp (UTC): {last.isoformat()}")

print("\n=== TIMESTAMP OVERLAP ===")

temperature_times = all_timestamps["temperature"]
precipitation_times = all_timestamps["precipitation"]

common_times = temperature_times & precipitation_times

print(f"Temperature timestamps: {len(temperature_times)}")
print(f"Precipitation timestamps: {len(precipitation_times)}")
print(f"Common timestamps: {len(common_times)}")
print(
    "Temperature timestamps without matching precipitation: "
    f"{len(temperature_times - precipitation_times)}"
)
print(
    "Precipitation timestamps without matching temperature: "
    f"{len(precipitation_times - temperature_times)}"
)

print("\nValidation completed.")
