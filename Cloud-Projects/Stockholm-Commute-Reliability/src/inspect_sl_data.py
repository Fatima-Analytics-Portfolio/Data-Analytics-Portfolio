
import json
from pathlib import Path
from collections import Counter
from datetime import datetime

# Find the most recently modified raw JSON file
data_dir = Path("data/raw")
files = sorted(
    data_dir.glob("sl_deviations_*.json"),
    key=lambda file: file.stat().st_mtime,
    reverse=True,
)

if not files:
    raise FileNotFoundError("No SL JSON files found in data/raw")

file_path = files[0]

with file_path.open(encoding="utf-8") as file:
    records = json.load(file)

if not isinstance(records, list):
    raise ValueError("Expected the API response to be a JSON list")

now = datetime.now().astimezone()

created_dates = []
languages = Counter()
transport_modes = Counter()
missing_ids = 0
within_publish_window = 0
outside_publish_window = 0
unknown_publish_window = 0

for record in records:
    if not record.get("deviation_case_id"):
        missing_ids += 1

    created = record.get("created")
    if created:
        try:
            created_dates.append(datetime.fromisoformat(created))
        except ValueError:
            pass

    for message in record.get("message_variants", []):
        languages[message.get("language", "unknown")] += 1

    for line in record.get("scope", {}).get("lines", []):
        transport_modes[line.get("transport_mode", "unknown")] += 1

    publish = record.get("publish", {})
    try:
        start = datetime.fromisoformat(publish["from"])
        end = datetime.fromisoformat(publish["upto"])

        if start <= now <= end:
            within_publish_window += 1
        else:
            outside_publish_window += 1
    except (KeyError, TypeError, ValueError):
        unknown_publish_window += 1

print(f"File: {file_path}")
print(f"Total records: {len(records)}")
print(f"Records missing IDs: {missing_ids}")
print(f"Within publish window: {within_publish_window}")
print(f"Outside publish window: {outside_publish_window}")
print(f"Unknown publish window: {unknown_publish_window}")

if created_dates:
    print(f"Earliest created: {min(created_dates).isoformat()}")
    print(f"Latest created: {max(created_dates).isoformat()}")

print(f"Message languages: {dict(languages)}")
print(f"Transport modes: {dict(transport_modes)}")
