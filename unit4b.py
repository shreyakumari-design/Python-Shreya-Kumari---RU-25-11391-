
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

# Step 1: Create CSV file
students = [
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Riya", "IT", 92, "Pass"],
    [3, "Rahul", "CSE", 65, "Fail"],
    [4, "Priya", "ECE", 78, "Pass"],
    [5, "Neha", "IT", 88, "Pass"],
    [6, "Ravi", "CSE", 72, "Pass"],
    [7, "Anjali", "ECE", 55, "Fail"],
    [8, "Karan", "IT", 60, "Fail"],
    [9, "Simran", "CSE", 95, "Pass"],
    [10, "Arjun", "ECE", 82, "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(students)

# Step 2: Read CSV file
records = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        records.append(row)

# Step 3: Calculate statistics by branch
groups = defaultdict(list)

for student in records:
    groups[student["Branch"]].append(student["Score"])

print("--- BRANCH STATISTICS ---")

for branch, scores in groups.items():
    print("\nBranch:", branch)
    print("Mean:", sum(scores) / len(scores))
    print("Minimum:", min(scores))
    print("Maximum:", max(scores))
    print("Count:", len(scores))

# Step 4: Filter students with score >= 70
filtered = [
    student for student in records
    if student["Score"] >= 70
]

print("\n--- FILTERED STUDENTS ---")

for student in filtered:
    print(student)

# Step 5: Export JSON file
with open("students.json", "w") as file:
    json.dump(filtered, file, indent=4)

# Step 6: Export XML file
root = ET.Element("Students")

for student in filtered:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        child = ET.SubElement(student_element, key)
        child.text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="  ")
tree.write("students.xml", encoding="utf-8",
           xml_declaration=True)

# Step 7: Export HTML file
html = """
<html>
<head>
<title>Student Report</title>
<style>
table {
    border-collapse: collapse;
    width: 70%;
}
th, td {
    border: 1px solid black;
    padding: 10px;
    text-align: center;
}
th {
    background-color: lightblue;
}
</style>
</head>
<body>
<h2>Student Performance Report</h2>
<table>
<tr>
<th>ID</th>
<th>Name</th>
<th>Branch</th>
<th>Score</th>
<th>Status</th>
</tr>
"""

for student in filtered:
    html += "<tr>"

    for value in student.values():
        html += "<td>" + str(value) + "</td>"

    html += "</tr>"

html += """
</table>
</body>
</html>
"""

with open("students.html", "w") as file:
    file.write(html)

print("\nAll files exported successfully!")
print("CSV, JSON, XML and HTML files created.")
