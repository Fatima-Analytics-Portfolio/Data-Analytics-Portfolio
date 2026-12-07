import csv
import json
from pathlib import Path

data_dir = Path("data/raw")

files = sorted(
    data_dir.glob("sl_deviations_*.json"),
    key=lambda file: file.stat().st_mtime,
    reverse=True,
)

if not files:
    raise FileNotFoundError("No SL JSON files found.")

with files[0].open(encoding="utf-8") as file:
    records = json.load(file)

status_path = data_dir / "sl_publication_status.json"

with status_path.open(encoding="utf-8") as file:
    status_records = json.load(file)

status_by_id = {
    record["deviation_case_id"]: record["publication_status"]
    for record in status_records
}

output_path = data_dir / "sl_deviations_prepared.csv"

rows = []

for record in records:
    message_variants = record.get("message_variants") or []
    message = message_variants[0] if message_variants else {}

    scope = record.get("scope") or {}

    lines = scope.get("lines") or []
    stop_areas = scope.get("stop_areas") or []

    rows.append({
        "deviation_case_id": record.get("deviation_case_id"),
        "created": record.get("created"),
        "modified": record.get("modified"),
        "publish_from": (record.get("publish") or {}).get("from"),
        "publish_upto": (record.get("publish") or {}).get("upto"),
        "publication_status": status_by_id.get(
            record.get("deviation_case_id"), "UNKNOWN"
        ),
        "message_language": message.get("language"),
        "message_header": message.get("header"),
        "message_details": message.get("details"),
        "transport_mode": "; ".join(sorted({
            str(line.get("transport_mode"))
            for line in lines
            if line.get("transport_mode")
        })),
        "line_designations": "; ".join(sorted({
            str(line.get("designation"))
            for line in lines
            if line.get("designation")
        })),
        "stop_areas": "; ".join(sorted({
            str(stop.get("name"))
            for stop in stop_areas
            if stop.get("name")
        })),
    })

fieldnames = list(rows[0].keys()) if rows else []

with output_path.open(
    "w", encoding="utf-8-sig", newline=""
) as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("=== SL Data Preparation Report ===")
print(f"Source file: {files[0].name}")
print(f"Rows prepared: {len(rows)}")
print(f"Columns: {len(fieldnames)}")
print(f"Output file: {output_path.resolve()}")

print("\nFirst 3 prepared records:")

for row in rows[:3]:
    print(
        f"ID: {row['deviation_case_id']} | "
        f"Mode: {row['transport_mode']} | "
        f"Status: {row['publication_status']} | "
        f"Title: {row['message_header']}"
    )
