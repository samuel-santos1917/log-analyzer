from collections import defaultdict

LOG_FILE = "auth.log"
THRESHOLD = 5

failed_attempts = defaultdict(int)

with open(LOG_FILE, "r") as file:
    for line in file:
        if "Failed password" in line:
            parts = line.split()
            if "from" in parts:
                ip_index = parts.index("from") + 1
                ip_address = parts[ip_index]
                failed_attempts[ip_address] += 1

print("=== Failed Login Analysis ===\n")

for ip, count in failed_attempts.items():
    if count >= THRESHOLD:
        print(f"ALERT: Possible brute-force attack from {ip} ({count} failed attempts)")
    else:
        print(f"INFO: {ip} - {count} failed attempts")