import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("student_data.csv")

# Display basic information
print("Dataset Information:")
print(df.info())

print("\nFirst 5 Rows:")
print(df.head())

# Handle missing values
df.fillna(df.mean(numeric_only=True), inplace=True)

# Average scores
print("\nAverage Scores:")
print("Assignment:", df["Assignment Score"].mean())
print("Midterm:", df["Midterm Score"].mean())
print("Final:", df["Final Score"].mean())

# Highest and lowest final scores
highest = df.loc[df["Final Score"].idxmax()]
lowest = df.loc[df["Final Score"].idxmin()]

print("\nHighest Final Score:")
print(highest)

print("\nLowest Final Score:")
print(lowest)

# Attendance below 75%
low_attendance = df[df["Attendance"] < 75]

print("\nStudents with Attendance Below 75%:")
print(low_attendance[["Student Name", "Attendance"]])

# Students at risk
risk_students = df[df["Final Score"] < 60]

print("\nStudents at Risk:")
print(risk_students[["Student Name", "Final Score"]])

# Average score by course
course_avg = df.groupby("Course")["Final Score"].mean()

print("\nAverage Score by Course:")
print(course_avg)

# Correlation
correlation = df["Attendance"].corr(df["Final Score"])

print("\nCorrelation Between Attendance and Final Score:")
print(correlation)
#chart1
plt.figure(figsize=(6,4))
plt.hist(df["Final Score"])
plt.title("Final Score Distribution")
plt.xlabel("Score")
plt.ylabel("Students")
plt.savefig("score_distribution.png")
plt.show()
#chart2
plt.figure(figsize=(6,4))
course_avg.plot(kind="bar")
plt.title("Average Final Score by Course")
plt.ylabel("Average Score")
plt.savefig("average_by_course.png")
plt.show()
#chart3
plt.figure(figsize=(6,4))
plt.scatter(df["Attendance"], df["Final Score"])
plt.title("Attendance vs Final Score")
plt.xlabel("Attendance")
plt.ylabel("Final Score")
plt.savefig("attendance_vs_final.png")
plt.show()
