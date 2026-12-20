import csv
import json
import xml.etree.ElementTree as ET
import html
import statistics

# Step 1: Create CSV File

students = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [101, "Rahul", "CSE", 85, "Pass"],
    [102, "Priya", "IT", 90, "Pass"],
    [103, "Amit", "CSE", 45, "Fail"],
    [104, "Neha", "ECE", 78, "Pass"],
    [105, "Ravi", "IT", 65, "Pass"],
    [106, "Anjali", "CSE", 95, "Pass"],
    [107, "Karan", "ECE", 35, "Fail"],
    [108, "Sneha", "IT", 88, "Pass"],
    [109, "Arjun", "CSE", 72, "Pass"],
    [110, "Pooja", "ECE", 80, "Pass"]
]

with open("students.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerows(students)

print("CSV File Created Successfully!")

# Step 2: Read CSV File

records = []

with open("students.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])

        records.append(row)

print("\nTotal Records:", len(records))

# Step 3: Calculate Statistics

scores = [record["Score"] for record in records]

print("\n========== SUMMARY STATISTICS ==========")

print("Mean Score:", statistics.mean(scores))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))
print("Total Students:", len(scores))

# Step 4: Group Statistics

groups = {}

for record in records:

    branch = record["Branch"]

    if branch not in groups:
        groups[branch] = []

    groups[branch].append(record["Score"])

print("\n========== BRANCH WISE STATISTICS ==========")

for branch, marks in groups.items():

    print("\nBranch:", branch)
    print("Count:", len(marks))
    print("Mean:", statistics.mean(marks))
    print("Minimum:", min(marks))
    print("Maximum:", max(marks))

# Step 5: Filter Records

filtered_records = []

for record in records:

    if record["Score"] >= 60:

        filtered_records.append(record)

print("\nQualified Students:")

for record in filtered_records:

    print(record["Name"], record["Score"])

# Step 6: Export JSON File

with open("students.json", "w") as file:

    json.dump(
        filtered_records,
        file,
        indent=4
    )

print("\nJSON File Created Successfully!")

# Step 7: Export XML File

root = ET.Element("Students")

for record in filtered_records:

    student = ET.SubElement(root, "Student")

    for key, value in record.items():

        child = ET.SubElement(student, key)

        child.text = str(value)

tree = ET.ElementTree(root)

ET.indent(tree, space="    ")

tree.write(
    "students.xml",
    encoding="utf-8",
    xml_declaration=True
)

print("XML File Created Successfully!")

# Step 8: Generate HTML Report

html_content = """
<!DOCTYPE html>
<html>
<head>
<title>Student Performance Report</title>

<style>

body {
    font-family: Arial;
    background-color: #f2f2f2;
    padding: 20px;
}

h1 {
    text-align: center;
    color: darkblue;
}

table {
    width: 100%;
    border-collapse: collapse;
    background-color: white;
}

th {
    background-color: navy;
    color: white;
}

td, th {
    border: 1px solid black;
    padding: 12px;
    text-align: center;
}

tr:nth-child(even) {
    background-color: lightgray;
}

</style>

</head>

<body>

<h1>Student Performance Report</h1>

<table>

<tr>
<th>ID</th>
<th>Name</th>
<th>Branch</th>
<th>Score</th>
<th>Status</th>
</tr>
"""

for record in filtered_records:

    html_content += "<tr>"

    for key in ["ID", "Name", "Branch", "Score", "Status"]:

        html_content += (
            "<td>" +
            html.escape(str(record[key])) +
            "</td>"
        )

    html_content += "</tr>"

html_content += """
</table>

</body>
</html>
"""

with open("students.html", "w") as file:

    file.write(html_content)

print("HTML Report Created Successfully!")

print("\n===== ETL PIPELINE COMPLETED =====")