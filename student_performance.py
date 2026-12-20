import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create Student DataFrame

data = {

    "Name": [
        "Rahul", "Priya", "Amit", "Neha", "Ravi",
        "Anjali", "Karan", "Sneha", "Arjun", "Pooja",
        "Vikas", "Simran", "Rohit", "Kavya", "Aman",
        "Riya", "Mohit", "Sakshi", "Varun", "Isha",
        "Nikhil", "Meena"
    ],

    "Python": [
        85, 90, 45, 78, 65, 95, 35, 88, 72, 80,
        67, 92, 55, 76, 81, 89, 48, 94, 70, 83,
        60, 91
    ],

    "Java": [
        80, 88, 50, 75, 70, 92, 40, 85, 78, 82,
        65, 90, 58, 79, 84, 87, 45, 91, 73, 86,
        62, 89
    ],

    "DBMS": [
        75, 92, 55, 80, 68, 90, 42, 87, 74, 85,
        69, 94, 60, 78, 83, 88, 50, 95, 71, 84,
        65, 93
    ],

    "DSA": [
        88, 85, 48, 72, 66, 96, 38, 90, 75, 81,
        64, 91, 53, 77, 86, 89, 47, 93, 69, 82,
        61, 90
    ],

    "Math": [
        82, 89, 52, 76, 71, 94, 45, 86, 79, 84,
        68, 93, 57, 80, 85, 90, 49, 92, 74, 87,
        63, 95
    ]
}

df = pd.DataFrame(data)

print("\n===== STUDENT DATA =====")
print(df)

# Step 2: Calculate Total Marks

subjects = ["Python", "Java", "DBMS", "DSA", "Math"]

df["Total"] = df[subjects].sum(axis=1)

# Step 3: Calculate Percentage

df["Percentage"] = df["Total"] / 5

# Step 4: Assign Grades

def calculate_grade(percentage):

    if percentage >= 90:
        return "A"

    elif percentage >= 80:
        return "B"

    elif percentage >= 70:
        return "C"

    elif percentage >= 60:
        return "D"

    else:
        return "F"


df["Grade"] = df["Percentage"].apply(calculate_grade)

print("\n===== STUDENT RESULT =====")

print(df)

# Step 5: Subject Average

subject_avg = df[subjects].mean()

print("\n===== SUBJECT AVERAGES =====")

print(subject_avg)

# Step 6: Grade Distribution

grade_count = df["Grade"].value_counts()

print("\n===== GRADE DISTRIBUTION =====")

print(grade_count)

# ==================================
# CHART 1: BAR CHART
# ==================================

plt.figure(figsize=(10, 6))

bars = plt.bar(
    subjects,
    subject_avg,
    label="Average Marks"
)

plt.title("Average Marks Per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.grid(axis="y", linestyle="--")

plt.legend()

# Value Labels

for bar in bars:

    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.2f}",
        ha="center",
        va="bottom"
    )

plt.savefig(
    "subject_bar_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==================================
# CHART 2: PIE CHART
# ==================================

plt.figure(figsize=(8, 8))

explode = [0.1] + [0] * (len(grade_count) - 1)

plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90,
    shadow=True
)

plt.title("Student Grade Distribution")

plt.legend(
    title="Grades",
    loc="best"
)

plt.savefig(
    "grade_pie_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==================================
# CHART 3: HISTOGRAM
# ==================================

plt.figure(figsize=(10, 6))

plt.hist(
    df["Percentage"],
    bins=6,
    edgecolor="black",
    label="Student Percentages"
)

plt.title("Distribution of Student Percentages")

plt.xlabel("Percentage")

plt.ylabel("Number of Students")

plt.grid(axis="y", linestyle="--")

plt.legend()

plt.savefig(
    "percentage_histogram.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Step 7: Save Student Report

df.to_csv("student_result_report.csv", index=False)

print("\n===== REPORT GENERATED SUCCESSFULLY =====")

print("1. subject_bar_chart.png")
print("2. grade_pie_chart.png")
print("3. percentage_histogram.png")
print("4. student_result_report.csv")