"""Download Johns Hopkins time series CSV files.

Saves files into ../data/
"""
import os
import requests

BASE_URL = "https://raw.githubusercontent.com/CSSEGISandData/COVID-19/master/csse_covid_19_data/csse_covid_19_time_series"
FILES = [
    "time_series_covid19_confirmed_global.csv",
    "time_series_covid19_deaths_global.csv",
    "time_series_covid19_recovered_global.csv",
]


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def download_file(name, dest_dir):
    url = f"{BASE_URL}/{name}"
    dest = os.path.join(dest_dir, name)
    print(f"Downloading {url} -> {dest}")
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    with open(dest, "wb") as f:
        f.write(r.content)
    return dest


def main(dest_dir="../data"):
    ensure_dir(dest_dir)
    downloaded = []
    for f in FILES:
        try:
            p = download_file(f, dest_dir)
            downloaded.append(p)
        except Exception as e:
            print(f"Failed to download {f}: {e}")
    print("Done. Downloaded files:")
    for d in downloaded:
        print(" -", d)


if __name__ == "__main__":
    main(os.path.join(os.path.dirname(__file__), "..", "data"))
