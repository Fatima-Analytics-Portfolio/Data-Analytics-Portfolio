
import json
from pathlib import Path
from collections import Counter
from datetime import datetime, timedelta

data_dir = Path("data/raw")
files = sorted(
    data_dir.glob("sl_deviations_*.json"),
    key=lambda file: file.stat().st_mtime,
    reverse=True,
)

if not files:
    raise FileNotFoundError("No raw SL data files found")

with files[0].open(encoding="utf-8") as file:
    records = json.load(file)

now = datetime.now().astimezone()
ids = []
created_dates = []
missing_messages = 0
missing_created = 0
invalid_created = 0
old_records = 0
recent_records = 0
year_counts = Counter()
unique_lines = {}

for record in records:
    case_id = record.get("deviation_case_id")
    if case_id is not None:
        ids.append(case_id)

    if not record.get("message_variants"):
        missing_messages += 1

    created = record.get("created")
    if not created:
        missing_created += 1
        continue

    try:
        created_at = datetime.fromisoformat(created)
        created_dates.append(created_at)
        year_counts[created_at.year] += 1

        age = now - created_at.astimezone(now.tzinfo)
        if age > timedelta(days=30):
            old_records += 1
        else:
            recent_records += 1
    except ValueError:
        invalid_created += 1

    for line in record.get("scope", {}).get("lines", []):
        mode = line.get("transport_mode", "unknown")
        designation = line.get("designation")
        if designation:
            unique_lines.setdefault(mode, set()).add(designation)

duplicate_ids = len(ids) - len(set(ids))

print("=== SL Data Quality Report ===")
print(f"Source file: {files[0].name}")
print(f"Total records: {len(records)}")
print(f"Unique IDs: {len(set(ids))}")
print(f"Duplicate ID occurrences: {duplicate_ids}")
print(f"Records without messages: {missing_messages}")
print(f"Records missing created date: {missing_created}")
print(f"Invalid created dates: {invalid_created}")
print(f"Records older than 30 days: {old_records}")
print(f"Records created within 30 days: {recent_records}")
print(f"Records by creation year: {dict(sorted(year_counts.items()))}")

print("\n=== Unique line designations by mode ===")
for mode, designations in sorted(unique_lines.items()):
    print(f"{mode}: {len(designations)} unique lines")
