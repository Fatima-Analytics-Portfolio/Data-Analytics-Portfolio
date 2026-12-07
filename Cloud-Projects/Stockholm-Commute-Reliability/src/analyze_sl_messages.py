from pathlib import Path

import pandas as pd

INPUT_FILE = Path("data/raw/sl_deviations_prepared.csv")
OUTPUT_FILE = Path("data/processed/sl_message_analysis.csv")

df = pd.read_csv(INPUT_FILE)

# Parse timestamps, preserving the timezone information.
date_columns = ["created", "modified", "publish_from", "publish_upto"]

for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce", utc=True)

# Combine the header and details for exploratory text analysis.
df["message_text"] = (
    df["message_header"].fillna("")
    + " "
    + df["message_details"].fillna("")
).str.lower()

# Exploratory categories only; these keywords do not prove the cause.
categories = {
    "roadwork": [
        "vägarbete",
        "vägarbet",
        "arbete på",
    ],
    "stop_change": [
        "hållplats",
        "hållplatser",
        "indragna",
        "flyttas",
        "flyttad",
    ],
    "traffic_disruption": [
        "försening",
        "inställd",
        "inställda",
        "störning",
        "störningar",
        "trafik",
    ],
    "weather": [
        "snö",
        "regn",
        "halka",
        "väder",
        "storm",
    ],
}

for category, keywords in categories.items():
    pattern = "|".join(keywords)
    df[f"mentions_{category}"] = df["message_text"].str.contains(
        pattern, regex=True, na=False
    )

# Summarize date fields.
print("=== DATE QUALITY ===")
for column in date_columns:
    print(f"{column}: missing/invalid = {df[column].isna().sum()}")

print("\n=== CREATED DATE RANGE (UTC) ===")
print(f"Earliest: {df['created'].min()}")
print(f"Latest:   {df['created'].max()}")

print("\n=== MESSAGE CATEGORIES ===")
for category in categories:
    column = f"mentions_{category}"
    print(f"{category}: {int(df[column].sum())}")

print("\n=== PUBLICATION STATUS ===")
print(df["publication_status"].value_counts(dropna=False).to_string())

print("\n=== OLDEST MESSAGES ===")
print(
    df.sort_values("created")[
        [
            "deviation_case_id",
            "created",
            "publish_upto",
            "message_header",
            "transport_mode",
        ]
    ].head(10).to_string(index=False)
)

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT_FILE, index=False)

print(f"\nAnalysis saved to: {OUTPUT_FILE}")