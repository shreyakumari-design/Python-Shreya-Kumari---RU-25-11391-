
import pandas as pd
import matplotlib.pyplot as plt

# Create student dataset (20 students, 5 subjects)
data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya", "Neha",
             "Ravi", "Anjali", "Karan", "Simran", "Arjun",
             "Pooja", "Vikas", "Sneha", "Rohit", "Kavya",
             "Nitin", "Meena", "Amit", "Sonal", "Raj"],

    "Math": [80, 70, 90, 60, 85, 55, 75, 88, 92, 67,
             73, 81, 59, 78, 84, 69, 95, 62, 76, 87],

    "Python": [85, 75, 95, 65, 80, 60, 78, 90, 89, 70,
               74, 83, 58, 79, 88, 72, 96, 64, 77, 91],

    "Java": [78, 72, 88, 62, 82, 58, 76, 86, 90, 68,
             71, 80, 55, 75, 85, 66, 93, 60, 74, 89],

    "DBMS": [82, 74, 91, 64, 84, 57, 77, 87, 93, 69,
             72, 82, 56, 80, 86, 68, 94, 63, 78, 90],

    "DSA": [79, 71, 92, 61, 83, 56, 74, 89, 91, 66,
            70, 84, 54, 77, 87, 65, 97, 59, 75, 88]
}

df = pd.DataFrame(data)

subjects = ["Math", "Python", "Java", "DBMS", "DSA"]

# Calculate total and percentage
df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"] / 5

# Grade calculation
def calculate_grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("--- STUDENT PERFORMANCE REPORT ---")
print(df)

# Subject averages
averages = df[subjects].mean()

print("\n--- SUBJECT AVERAGES ---")
print(averages)

# 1. BAR CHART
plt.figure(figsize=(9, 5))

bars = plt.bar(
    subjects,
    averages,
    label="Average Marks"
)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        round(bar.get_height(), 2),
        ha="center",
        va="bottom"
    )

plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.legend()
plt.grid(axis="y")

plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# 2. PIE CHART
grade_count = df["Grade"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=[0.1] + [0] * (len(grade_count)-1),
    startangle=90
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")

plt.savefig("pie_chart.png", dpi=300)
plt.show()

# 3. HISTOGRAM
plt.figure(figsize=(8, 5))

plt.hist(
    df["Percentage"],
    bins=6,
    edgecolor="black",
    label="Students"
)

plt.title("Overall Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y")

plt.savefig("histogram.png", dpi=300)
plt.show()

print("\nAll three charts saved successfully!")
