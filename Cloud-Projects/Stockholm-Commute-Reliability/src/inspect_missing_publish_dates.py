from pathlib import Path

import pandas as pd

INPUT_FILE = Path("data/raw/sl_deviations_prepared.csv")

df = pd.read_csv(INPUT_FILE)

date_columns = ["created", "modified", "publish_from", "publish_upto"]

for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce", utc=True)

missing_from = df[df["publish_from"].isna()].copy()
missing_upto = df[df["publish_upto"].isna()].copy()

print("=== MISSING PUBLISH_FROM ===")
print(f"Rows: {len(missing_from)}")
print(
    missing_from[
        [
            "deviation_case_id",
            "created",
            "modified",
            "publish_from",
            "publish_upto",
            "publication_status",
            "message_header",
            "transport_mode",
        ]
    ].head(20).to_string(index=False)
)

print("\n=== MISSING PUBLISH_UPTO ===")
print(f"Rows: {len(missing_upto)}")
print(
    missing_upto[
        [
            "deviation_case_id",
            "created",
            "modified",
            "publish_from",
            "publish_upto",
            "publication_status",
            "message_header",
        ]
    ].to_string(index=False)
)

print("\n=== MISSINGNESS BY PUBLICATION STATUS ===")
print(
    df.assign(
        missing_publish_from=df["publish_from"].isna(),
        missing_publish_upto=df["publish_upto"].isna(),
    )
    .groupby("publication_status")[
        ["missing_publish_from", "missing_publish_upto"]
    ]
    .sum()
    .to_string()
)
import json
from pathlib import Path

import pandas as pd

PREPARED_FILE = Path("data/raw/sl_deviations_prepared.csv")
RAW_FILE = Path("data/raw/sl_deviations_20261027_215300.json")

prepared = pd.read_csv(PREPARED_FILE)

missing_ids = set(
    prepared.loc[
        prepared["publish_from"].isna()
        | prepared["publish_upto"].isna(),
        "deviation_case_id",
    ].astype(str)
)

with RAW_FILE.open(encoding="utf-8") as file:
    raw_data = json.load(file)

# Support either a top-level list or a dictionary containing records.
if isinstance(raw_data, list):
    records = raw_data
elif isinstance(raw_data, dict):
    records = raw_data.get("messages", raw_data.get("data", []))
else:
    records = []

print("Raw top-level type:", type(raw_data).__name__)
print("Raw records found:", len(records))

matches = []

for record in records:
    record_id = str(record.get("deviation_case_id", record.get("id", "")))

    if record_id in missing_ids:
        matches.append(record)

print("Matching records:", len(matches))

for record in matches[:5]:
    print("\n--- RAW RECORD ---")
    print(json.dumps(record, ensure_ascii=False, indent=2))