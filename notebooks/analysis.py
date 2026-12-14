import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv("dataset/student_performance.csv")

# Display dataset
print(df)

# Display first 5 records
print("First 5 Students:")
print(df.head())

# Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# Column Names
print("\nColumn Names:")
print(df.columns)

# Dataset Information
print("\nDataset Information:")
print(df.info())

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

# Calculate Total Marks
df["Total"] = df["Maths"] + df["Science"] + df["English"]

# Calculate Average Marks
df["Average"] = df["Total"] / 3

# Display Student Performance
print("\nStudent Performance:")
print(df[["Name", "Total", "Average"]])

# Assign Grades
def calculate_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 40:
        return "C"
    else:
        return "Fail"

df["Grade"] = df["Average"].apply(calculate_grade)

# Display Grades
print("\nStudent Grades:")
print(df[["Name", "Average", "Grade"]])

# Subject-wise Average Marks
subjects = ["Maths", "Science", "English"]
averages = [df["Maths"].mean(), df["Science"].mean(), df["English"].mean()]

plt.figure(figsize=(8, 5))
plt.bar(subjects, averages)
plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.savefig("graphs/subject_average.png")
plt.show()
# Attendance vs Average Marks
plt.figure(figsize=(8, 5))

plt.scatter(df["Attendance"], df["Average"])

plt.title("Attendance vs Average Marks")
plt.xlabel("Attendance (%)")
plt.ylabel("Average Marks")

plt.savefig("graphs/attendance_vs_average.png")
plt.show()
# Top 5 Students
top_students = df.sort_values(
    by="Average", ascending=False
).head(5)

print("\nTop 5 Students:")
print(top_students[["Name", "Total", "Average", "Grade"]])
# Final Analysis
print("\n----- Final Analysis -----")

print("Total Students:", len(df))

print("Average Maths Marks:", df["Maths"].mean())
print("Average Science Marks:", df["Science"].mean())
print("Average English Marks:", df["English"].mean())

print("Average Attendance:", df["Attendance"].mean(), "%")

print("Top Performer:", df.loc[df["Average"].idxmax(), "Name"])

print("Lowest Performer:", df.loc[df["Average"].idxmin(), "Name"])

print("\nGrade Distribution:")
print(df["Grade"].value_counts())