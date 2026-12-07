
import requests
import json
from pathlib import Path
from datetime import datetime

API_URL = "https://deviations.integration.sl.se/v1/messages"

print("Fetching SL transport disruption data...")

try:
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()

    data = response.json()

    print(f"HTTP status: {response.status_code}")
    print(f"Records received: {len(data)}")

    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    filename = (
        output_dir
        / f"sl_deviations_{datetime.now():%Y%m%d_%H%M%S}.json"
    )

    with filename.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

    print(f"Saved to: {filename.resolve()}")

    if data:
        print("\nFirst record preview:")
        print(json.dumps(data[0], ensure_ascii=False, indent=2)[:1500])
    else:
        print("No current disruption records returned.")

except requests.RequestException as error:
    print(f"API request failed: {error}")
except (ValueError, OSError) as error:
    print(f"Data processing or file error: {error}")
