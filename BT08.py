from pathlib import Path
import pandas as pd
import json
from datetime import datetime
folder = Path("logs")
all_data = []
for f in folder.iterdir():
    date_str = f.stem.split("_")[1]
for file in folder.glob("*json"):
    date_str = file.stem.split("_")[1]
    log_date = datetime.strptime(date_str, "%Y-%m-%d")

    with open(file, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, list):
        for entry in data:
            entry["date"] = log_date
            all_data.append(entry)
    elif isinstance(data, dict):
        data["date"] = log_date
        all_data.append(data)
df = pd.DataFrame(all_data)
daily_report = df.groupby("date")["duration"].sum().reset_index()

daily_report.to_csv("daily_report.csv", index=False)

print("Đã xuất daily_report.csv:")
print(daily_report)