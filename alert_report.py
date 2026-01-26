
import csv
from collections import defaultdict
from datetime import datetime

alerts = defaultdict(list)

with open("logs.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue

        parts = line.split(",")
        if len(parts) != 4:
            continue

        timestamp_str, username, ip, status = [p.strip() for p in parts]

        try:
            timestamp = datetime.fromisoformat(timestamp_str)
        except ValueError:
            continue

        if status.upper() == "FAILED":
            alerts[ip].append({
                "username": username,
                "timestamp": timestamp
            })

with open("alerts.csv", "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow([
        "IP",
        "Usernames",
        "Failed_Attempts",
        "Risk_Level",
        "First_Attempt",
        "Last_Attempt"
    ])

    for ip, entries in alerts.items():
        usernames = sorted({e["username"] for e in entries})
        attempts = len(entries)

        if attempts <= 2:
            risk = "Low"
        elif attempts <= 5:
            risk = "Medium"
        else:
            risk = "High"

        timestamps = [e["timestamp"] for e in entries]

        writer.writerow([
            ip,
            ", ".join(usernames),
            attempts,
            risk,
            min(timestamps).isoformat(sep=" "),
            max(timestamps).isoformat(sep=" ")
        ])

print("Alert report generated: alerts.csv")