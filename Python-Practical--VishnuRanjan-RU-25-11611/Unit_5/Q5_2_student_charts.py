# Name:  Vishnu Ranjan
# Roll Number (ERP):  RU-25-11611
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.2 - Multi-Chart Student Performance Report

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                  # save files without needing a display window
import matplotlib.pyplot as plt

np.random.seed(7)

# ---- 1. Build a DataFrame of 24 students x 5 subjects ----
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
names = ["Aarav", "Diya", "Kabir", "Meera", "Rohan", "Sana", "Vihaan", "Isha",
         "Arjun", "Priya", "Karan", "Neha", "Rahul", "Anaya", "Dev", "Tara",
         "Yash", "Riya", "Manav", "Kiara", "Om", "Zoya", "Harsh", "Pooja"]
student_level = np.random.normal(65, 16, size=(len(names), 1))     # each student's overall ability
noise = np.random.normal(0, 8, size=(len(names), len(subjects)))   # subject-wise variation
marks = np.clip(np.round(student_level + noise), 20, 100).astype(int)
df = pd.DataFrame(marks, columns=subjects)
df.insert(0, "Name", names)

# ---- 2. Compute totals, percentages, grades ----
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    if p >= 85:
        return "A"
    elif p >= 70:
        return "B"
    elif p >= 55:
        return "C"
    elif p >= 40:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
print(df.to_string(index=False))

subject_avg = df[subjects].mean()
print("\nSubject averages:\n", subject_avg.round(2))

grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
print("\nGrade distribution:\n", grade_counts)

df.to_csv("student_results.csv", index=False)

# ---- 3a. Bar chart: average marks per subject ----
colors = ["#4C78A8", "#F58518", "#54A24B", "#E45756", "#72B7B2"]
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subject_avg.index, subject_avg.values, color=colors, label="Average marks")
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.8,
            f"{bar.get_height():.1f}", ha="center", fontsize=10, fontweight="bold")
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("bar_chart_subject_avg.png", dpi=300)
plt.close(fig)

# ---- 3b. Pie chart: grade distribution (top slice exploded) ----
nonzero = grade_counts[grade_counts > 0]
explode = [0.0] * len(nonzero)
explode[nonzero.values.argmax()] = 0.1            # explode the largest slice
pie_colors = {"A": "#54A24B", "B": "#4C78A8", "C": "#F2CF5B", "D": "#F58518", "F": "#E45756"}
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(nonzero.values, labels=nonzero.index, autopct="%1.1f%%", explode=explode,
       colors=[pie_colors[g] for g in nonzero.index], startangle=90, shadow=True,
       textprops={"fontsize": 11})
ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
ax.legend(nonzero.index, title="Grade", loc="upper left", bbox_to_anchor=(1, 1))
fig.tight_layout()
fig.savefig("pie_chart_grades.png", dpi=300)
plt.close(fig)

# ---- 3c. Histogram: distribution of overall percentages ----
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C78A8", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--",
           label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("histogram_percentages.png", dpi=300)
plt.close(fig)

print("\nSaved: bar_chart_subject_avg.png, pie_chart_grades.png, histogram_percentages.png")
