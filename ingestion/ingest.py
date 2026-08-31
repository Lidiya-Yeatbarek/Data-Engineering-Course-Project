import requests
from pathlib import Path

YEAR = 2018

# NOAA GSOD station IDs
STATIONS = {
    "denver": "72565003017",
    "new_york": "72503014732",
    "miami": "72202012839",
}

BASE_URL = "https://www.ncei.noaa.gov/data/global-summary-of-the-day/access"

OUTPUT_DIR = Path("../data/raw/noaa") / str(YEAR)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def download_station(name, station_id):
    url = f"{BASE_URL}/{YEAR}/{station_id}.csv"
    output_file = OUTPUT_DIR / f"{name}_{YEAR}.csv"

    print(f"Downloading {name}...")

    response = requests.get(url, timeout=30)

    if response.status_code == 200:
        output_file.write_bytes(response.content)
        print(f"Saved: {output_file}")
    else:
        print(f"Failed: {response.status_code} - {url}")


for name, station_id in STATIONS.items():
    download_station(name, station_id)