import json
import requests
from pathlib import Path

BASE_URL = (
    "https://opendata-download-metobs.smhi.se/"
    "api/version/1.0/parameter"
)

STATION_ID = "98230"
PERIOD = "latest-months"

PARAMETERS = {
    "temperature": "1",
    "precipitation": "7",
}

output_dir = Path("data/raw")
output_dir.mkdir(parents=True, exist_ok=True)

for name, parameter_id in PARAMETERS.items():
    url = (
        f"{BASE_URL}/{parameter_id}"
        f"/station/{STATION_ID}"
        f"/period/{PERIOD}/data.json"
    )

    print(f"\nDownloading {name} data...")

    try:
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        data = response.json()

        values = data.get("value", [])

        output_path = output_dir / f"smhi_{name}_{PERIOD}.json"

        with output_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

        print(f"HTTP status: {response.status_code}")
        print(f"Measurements received: {len(values)}")
        print(f"Parameter: {data.get('parameter', {}).get('name')}")
        print(f"Station: {data.get('station', {}).get('name')}")
        print(f"Saved to: {output_path.resolve()}")

        print("\nFirst 3 measurements:")
        for item in values[:3]:
            print(
                f"Date: {item.get('date')} | "
                f"Value: {item.get('value')} | "
                f"Quality: {item.get('quality')}"
            )

    except requests.RequestException as error:
        print(f"API request failed: {error}")
    except (ValueError, OSError) as error:
        print(f"Data or file error: {error}")
