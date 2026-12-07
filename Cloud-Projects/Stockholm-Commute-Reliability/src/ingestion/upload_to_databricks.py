
import os
from pathlib import Path

from dotenv import load_dotenv
from databricks.sdk import WorkspaceClient

# Load credentials from the project root .env file
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

# Connect to Databricks
client = WorkspaceClient()

# Local files and their Databricks destinations
FILES = {
    "data/raw/sl_deviations_20261027_215300.json":
        "/Volumes/sl_commute/raw/landing/sl_deviations/sl_deviations_20261027_215300.json",

    "data/raw/smhi_temperature_latest-months.json":
        "/Volumes/sl_commute/raw/landing/smhi/smhi_temperature_latest-months.json",

    "data/raw/smhi_precipitation_latest-months.json":
        "/Volumes/sl_commute/raw/landing/smhi/smhi_precipitation_latest-months.json",
}

for local_file, remote_file in FILES.items():
    source = PROJECT_ROOT / local_file

    if not source.exists():
        raise FileNotFoundError(f"File not found: {source}")

    with source.open("rb") as file:
        client.files.upload(remote_file, file, overwrite=True)

    print(f"Uploaded: {local_file}")

print("All files uploaded successfully.")
