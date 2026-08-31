import pandas as pd
from pathlib import Path

input_dir = Path("../data/raw/noaa/2018")
output_dir = Path("../data/processed")
output_dir.mkdir(parents=True, exist_ok=True)

files = list(input_dir.glob("*.csv"))

df = pd.concat(
    [pd.read_csv(file) for file in files],
    ignore_index=True
)

columns = [
    "STATION",
    "DATE",
    "LATITUDE",
    "LONGITUDE",
    "NAME",
    "TEMP",
    "DEWP",
    "SLP",
    "WDSP",
    "MAX",
    "MIN",
    "PRCP"
]

df = df[columns]

df["DATE"] = pd.to_datetime(df["DATE"])

numeric_columns = [
    "TEMP",
    "DEWP",
    "SLP",
    "WDSP",
    "MAX",
    "MIN",
    "PRCP"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

df.to_csv(output_dir / "weather.csv", index=False)

print(f"Rows: {len(df)}")
print(f"Saved: {output_dir / 'weather.csv'}")