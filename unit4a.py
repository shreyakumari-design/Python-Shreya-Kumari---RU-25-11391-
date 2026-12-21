
from collections import Counter
from datetime import datetime

# Create sample log file
logs = []

for i in range(1, 21):
    if i % 3 == 0:
        level = "ERROR"
        message = "Database connection failed"
    elif i % 2 == 0:
        level = "WARNING"
        message = "High memory usage detected"
    else:
        level = "INFO"
        message = "Server running successfully"

    logs.append(
        f"2026-12-21 09:{i:02d}:00 {level} {message}"
    )

# Write log file
with open("server.log", "w") as file:
    file.write("\n".join(logs))

# Read log file
with open("server.log", "r") as file:
    data = file.readlines()

total_lines = len(data)
total_words = 0
total_characters = 0

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

all_words = []

for line in data:
    words = line.split()

    total_words += len(words)
    total_characters += len(line)

    for word in words:
        all_words.append(word.lower())

    for level in severity:
        if level in words:
            severity[level] += 1

# Find top 5 frequent words
word_count = Counter(all_words)
top_words = word_count.most_common(5)

# Generate report
report = f"""
--- SERVER LOG REPORT ---

Total Lines: {total_lines}
Total Words: {total_words}
Total Characters: {total_characters}

INFO: {severity['INFO']}
WARNING: {severity['WARNING']}
ERROR: {severity['ERROR']}

Top 5 Frequent Words:
{top_words}
"""

# Write report
with open("report.txt", "w") as file:
    file.write(report)

# Append timestamp to audit file
with open("audit.txt", "a") as file:
    file.write(
        "Report generated at: "
        + str(datetime.now()) + "\n"
    )

print(report)
print("Report saved successfully!")
