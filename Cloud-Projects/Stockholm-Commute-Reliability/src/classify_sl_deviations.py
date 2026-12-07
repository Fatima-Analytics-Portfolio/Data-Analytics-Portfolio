
import json
from pathlib import Path
from datetime import datetime
from collections import Counter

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
results = []
status_counts = Counter()

for record in records:
    publish = record.get("publish", {})

    try:
        start = datetime.fromisoformat(publish["from"])
        end = datetime.fromisoformat(publish["upto"])

        if start.tzinfo is None or end.tzinfo is None:
            status = "UNKNOWN"
        elif now < start:
            status = "NOT_STARTED"
        elif now > end:
            status = "EXPIRED"
        else:
            status = "IN_PUBLISH_WINDOW"

    except (KeyError, TypeError, ValueError):
        status = "UNKNOWN"

    results.append({
        "deviation_case_id": record.get("deviation_case_id"),
        "created": record.get("created"),
        "publish_from": publish.get("from"),
        "publish_upto": publish.get("upto"),
        "publication_status": status,
    })

    status_counts[status] += 1

output_path = data_dir / "sl_publication_status.json"

with output_path.open("w", encoding="utf-8") as file:
    json.dump(results, file, ensure_ascii=False, indent=2)

print("=== Publication Status Summary ===")
print(f"Records processed: {len(results)}")

for status, count in sorted(status_counts.items()):
    print(f"{status}: {count}")

print(f"\nReport saved to: {output_path.resolve()}")
print("\nFirst 5 classified records:")

for record in results[:5]:
    print(
        record["deviation_case_id"],
        record["publication_status"],
        record["publish_upto"],
    )
