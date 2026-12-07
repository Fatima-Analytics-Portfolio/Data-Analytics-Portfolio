import requests

BASE_URL = (
    "https://opendata-download-metobs.smhi.se/"
    "api/version/1.0/parameter"
)

PARAMETERS = {
    "Air temperature": "1",
    "Hourly precipitation": "7",
}

STATION_ID = "98230"

for name, parameter_id in PARAMETERS.items():
    url = f"{BASE_URL}/{parameter_id}.json"

    print(f"\n=== {name} ===")

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        parameter_data = response.json()

        station = next(
            (
                item
                for item in parameter_data.get("station", [])
                if str(item.get("key")) == STATION_ID
            ),
            None,
        )

        if not station:
            print("Station not found.")
            continue

        print(f"Station: {station.get('name')}")

        station_url = (
            f"{BASE_URL}/{parameter_id}/station/{STATION_ID}.json"
        )

        station_response = requests.get(
            station_url, timeout=30
        )
        station_response.raise_for_status()
        station_data = station_response.json()

        print("Available periods:")

        for period in station_data.get("period", []):
            print(
                f"- {period.get('key')}: "
                f"{period.get('title')}"
            )

            for link in period.get("link", []):
                if link.get("rel") == "data":
                    print(f"  Data URL: {link.get('href')}")

    except requests.RequestException as error:
        print(f"API request failed: {error}")
    except ValueError as error:
        print(f"Invalid JSON response: {error}")
