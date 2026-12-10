import csv
import os
from datetime import datetime

LOG_FILE = "audit_logs.csv"

def log_query(question, sql_query, status, latency_ms, retries=0):
    file_exists = os.path.isfile(LOG_FILE)
    with open(LOG_FILE, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Timestamp", "Question", "Generated_SQL", "Status", "Latency_ms", "Self_Heal_Retries"])
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            question,
            sql_query,
            status,
            round(latency_ms, 2),
            retries
        ])
