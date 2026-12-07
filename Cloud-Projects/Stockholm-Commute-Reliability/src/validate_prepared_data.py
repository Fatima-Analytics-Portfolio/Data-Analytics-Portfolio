import csv
from collections import Counter
from pathlib import Path

file_path = Path("data/raw/sl_deviations_prepared.csv")

with file_path.open(
    "r", encoding="utf-8-sig", newline=""
) as file:
    reader = csv.DictReader(file)
    rows = list(reader)
    columns = reader.fieldnames or []

print("=== Prepared Data Validation ===")
print(f"Total rows: {len(rows)}")
print(f"Total columns: {len(columns)}")
print(f"Unique IDs: {len(set(row['deviation_case_id'] for row in rows))}")

print("\n=== Missing Values ===")

for column in columns:
    missing = sum(
        1 for row in rows
        if not (row.get(column) or "").strip()
    )
    print(f"{column}: {missing}")

print("\n=== Transport Modes ===")

mode_counts = Counter()

for row in rows:
    modes = [
        mode.strip()
        for mode in (row.get("transport_mode") or "").split(";")
        if mode.strip()
    ]

    if not modes:
        mode_counts["UNKNOWN"] += 1
    else:
        mode_counts.update(modes)

for mode, count in mode_counts.most_common():
    print(f"{mode}: {count}")

print("\n=== Publication Status ===")

status_counts = Counter(
    row.get("publication_status") or "UNKNOWN"
    for row in rows
)

for status, count in status_counts.most_common():
    print(f"{status}: {count}")

print("\nValidation completed.")
