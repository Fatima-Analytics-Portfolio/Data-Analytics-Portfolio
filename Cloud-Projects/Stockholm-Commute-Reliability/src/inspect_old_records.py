
import json
from pathlib import Path
from datetime import datetime, timedelta

data_dir = Path("data/raw")
files = sorted(
    data_dir.glob("sl_deviations_*.json"),
    key=lambda file: file.stat().st_mtime,
    reverse=True,
)

if not files:
    raise FileNotFoundError("No SL JSON files found")

with files[0].open(encoding="utf-8") as file:
    records = json.load(file)

now = datetime.now().astimezone()
cutoff = now - timedelta(days=30)
old_records = []

for record in records:
    created = record.get("created")

    if not created:
        continue

    try:
        created_at = datetime.fromisoformat(created)
    except ValueError:
        continue

    if created_at.astimezone(now.tzinfo) < cutoff:
        old_records.append((created_at, record))

old_records.sort(key=lambda item: item[0])

print(f"Old records found: {len(old_records)}")
print("Showing up to 10 oldest records:\n")

for created_at, record in old_records[:10]:
    publish = record.get("publish", {})
    messages = record.get("message_variants", [])
    scope = record.get("scope", {})

    header = messages[0].get("header", "") if messages else ""
    details = messages[0].get("details", "") if messages else ""
    lines = [
        line.get("designation")
        for line in scope.get("lines", [])
        if line.get("designation")
    ]

    print(f"ID: {record.get('deviation_case_id')}")
    print(f"Created: {created_at.isoformat()}")
    print(f"Publish from: {publish.get('from')}")
    print(f"Publish until: {publish.get('upto')}")
    print(f"Lines: {', '.join(lines)}")
    print(f"Header: {header}")
    print(f"Details: {details[:300]}")
    print("-" * 60)
