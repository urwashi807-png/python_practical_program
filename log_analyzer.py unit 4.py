import datetime
from collections import Counter

# Step 1: Generate Server Log File

logs = [
    "2026-12-20 09:00:01 INFO Server started successfully",
    "2026-12-20 09:01:02 INFO User login successful",
    "2026-12-20 09:02:03 WARNING High memory usage detected",
    "2026-12-20 09:03:04 ERROR Database connection failed",
    "2026-12-20 09:04:05 INFO Request processed successfully",
    "2026-12-20 09:05:06 INFO Server running normally",
    "2026-12-20 09:06:07 WARNING Disk space is low",
    "2026-12-20 09:07:08 ERROR File not found",
    "2026-12-20 09:08:09 INFO User logout successful",
    "2026-12-20 09:09:10 INFO New request received",
    "2026-12-20 09:10:11 ERROR Network connection failed",
    "2026-12-20 09:11:12 WARNING CPU usage is high",
    "2026-12-20 09:12:13 INFO Backup completed successfully",
    "2026-12-20 09:13:14 INFO Server running normally",
    "2026-12-20 09:14:15 ERROR Authentication failed",
    "2026-12-20 09:15:16 INFO User login successful",
    "2026-12-20 09:16:17 WARNING Memory limit exceeded",
    "2026-12-20 09:17:18 INFO Data saved successfully",
    "2026-12-20 09:18:19 ERROR Database connection failed",
    "2026-12-20 09:19:20 INFO Server stopped successfully"
]

# Step 2: Write Log File

with open("server.log", "w") as file:

    for log in logs:
        file.write(log + "\n")

print("Server log file created successfully!")

# Step 3: Read Log File

with open("server.log", "r") as file:

    content = file.read()

lines = content.splitlines()

total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)

# Step 4: Count Severity Levels

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:

    for level in severity:

        if level in line:
            severity[level] += 1

# Step 5: Find Top 5 Frequent Words

words = content.lower().split()

clean_words = []

for word in words:

    word = word.strip(".,:!?")

    if word not in ["2026-12-20"]:
        clean_words.append(word)

word_count = Counter(clean_words)

top_words = word_count.most_common(5)

# Step 6: Generate Report

report = f"""
========== SERVER LOG ANALYSIS REPORT ==========

Total Lines: {total_lines}

Total Words: {total_words}

Total Characters: {total_characters}

---------- SEVERITY REPORT ----------

INFO: {severity['INFO']}
WARNING: {severity['WARNING']}
ERROR: {severity['ERROR']}

---------- TOP 5 FREQUENT WORDS ----------

"""

for word, count in top_words:

    report += f"{word}: {count}\n"

report += "\n========== END OF REPORT =========="

# Step 7: Write Report

with open("report.txt", "w") as file:

    file.write(report)

print("Report generated successfully!")

# Step 8: Append Audit Log

with open("audit.txt", "a") as file:

    timestamp = datetime.datetime.now()

    file.write(
        f"Execution completed at: {timestamp}\n"
    )

print("Audit log updated successfully!")

print("\n", report)