This project analyzes log files to detect suspicious IP activity such as repeated access attempts, potential brute force behavior, and abnormal traffic patterns.

The goal is to simulate tasks performed by a SOC Level 1 analyst when reviewing alerts and logs from a SIEM.

 How to Run

1. Clone the repository
2. Ensure Python 3 is installed
3. Place the log file in the same directory
4. Run the script:

python logAnalyzer.py


 Example Output

Suspicious IPs detected:
- 192.168.1.10 → High activity detected
- 10.0.0.5 → Possible brute force behavior


 Skills Demonstrated

- Log analysis
- Python scripting
- Security monitoring
- SOC Level 1 fundamentals





## Alert Report

The alert_report.py script uses the results of the log analysis to generate
a CSV report containing detected alerts.

This script is intended to be run after log_analyzer.py.
