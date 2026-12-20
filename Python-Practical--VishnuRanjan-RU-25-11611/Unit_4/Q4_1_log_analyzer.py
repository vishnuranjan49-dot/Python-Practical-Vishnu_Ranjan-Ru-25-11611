# Name:  Vishnu Ranjan
# Roll Number (ERP):  RU-25-11611
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import os
import re
from collections import Counter
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE, "server.log")
REPORT_FILE = os.path.join(BASE, "report.txt")
AUDIT_FILE = os.path.join(BASE, "audit.txt")

LOG_LINES = [
    "2026-12-01 08:00:01 INFO Server started successfully",
    "2026-12-01 08:05:13 INFO User login successful for user admin",
    "2026-12-01 08:15:42 WARNING Disk usage is above 80 percent",
    "2026-12-01 08:30:09 INFO Database connection established",
    "2026-12-01 08:45:55 ERROR Failed to connect to payment gateway",
    "2026-12-01 09:00:00 INFO Scheduled backup started",
    "2026-12-01 09:12:31 INFO Backup completed successfully",
    "2026-12-01 09:20:18 WARNING Memory usage is high",
    "2026-12-01 09:35:47 ERROR Database query timeout after 30 seconds",
    "2026-12-01 09:50:03 INFO User login successful for user guest",
    "2026-12-01 10:05:22 INFO Cache cleared successfully",
    "2026-12-01 10:15:59 WARNING Slow response from authentication service",
    "2026-12-01 10:30:11 ERROR Unable to send email notification",
    "2026-12-01 10:45:36 INFO Configuration reloaded",
    "2026-12-01 11:00:00 INFO Health check passed",
    "2026-12-01 11:10:27 WARNING Disk usage is above 85 percent",
    "2026-12-01 11:25:44 ERROR Failed to connect to payment gateway",
    "2026-12-01 11:40:08 INFO User logout successful for user guest",
    "2026-12-01 11:55:30 INFO Health check passed",
    "2026-12-01 12:10:15 WARNING Memory usage is high",
    "2026-12-01 12:30:00 INFO Server shutdown initiated",
    "2026-12-01 12:30:05 INFO Server stopped successfully",
]


def create_log():
    with open(LOG_FILE, "w") as f:                 # write mode
        for line in LOG_LINES:
            f.write(line + "\n")
    print(f"Created {os.path.basename(LOG_FILE)} with {len(LOG_LINES)} lines.")


def analyze():
    total_lines = total_words = total_chars = 0
    levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    words = []

    with open(LOG_FILE, "r") as f:                 # read mode
        for line in f:
            total_lines += 1
            total_chars += len(line)
            parts = line.split()
            total_words += len(parts)
            if len(parts) >= 3 and parts[2] in levels:
                levels[parts[2]] += 1
            # message words only (skip date, time, level), lowercase, letters only
            message = " ".join(parts[3:]).lower()
            words.extend(re.findall(r"[a-z]+", message))

    top5 = Counter(words).most_common(5)
    return total_lines, total_words, total_chars, levels, top5


def write_report(total_lines, total_words, total_chars, levels, top5):
    with open(REPORT_FILE, "w") as f:
        f.write("=" * 45 + "\n")
        f.write("          SERVER LOG ANALYSIS REPORT\n")
        f.write("=" * 45 + "\n")
        f.write(f"Total lines      : {total_lines}\n")
        f.write(f"Total words      : {total_words}\n")
        f.write(f"Total characters : {total_chars}\n\n")
        f.write("Severity counts:\n")
        for level, count in levels.items():
            f.write(f"  {level:<8}: {count}\n")
        f.write("\nTop 5 most frequent words (message text):\n")
        for rank, (word, count) in enumerate(top5, start=1):
            f.write(f"  {rank}. {word:<15} {count}\n")
    print(f"Report written to {os.path.basename(REPORT_FILE)}")


def append_audit():
    stamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    with open(AUDIT_FILE, "a") as f:               # append mode
        f.write(f"[{stamp}] Log analysis executed. Report generated: report.txt\n")
    print(f"Audit entry appended to {os.path.basename(AUDIT_FILE)}")


def main():
    create_log()
    stats = analyze()
    write_report(*stats)
    append_audit()
    print("\n--- Contents of report.txt ---")
    with open(REPORT_FILE) as f:
        print(f.read())


if __name__ == "__main__":
    main()
