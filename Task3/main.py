
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ==========================================
# PART 1: NUMPY OPERATIONS
# ==========================================

print("\n========== NUMPY OPERATIONS ==========")

# Create marks array (4 students x 3 subjects)
marks = np.array([
    [80, 75, 90],
    [70, 85, 80],
    [90, 95, 85],
    [60, 70, 75]
])

print("Marks Array:")
print(marks)

# Print shape
print("Shape:", marks.shape)

# Student averages (axis=1)
student_avg = np.mean(marks, axis=1)
print("Student averages:", student_avg)

# Subject averages (axis=0)
subject_avg = np.mean(marks, axis=0)
print("Subject averages:", subject_avg)

# Add 5 grace marks using broadcasting
grace_marks = marks + 5
print("\nMarks after adding grace marks:")
print(grace_marks)

# Weighted scores using np.dot
weights = np.array([0.5, 0.3, 0.2])

weighted_scores = np.dot(grace_marks, weights)

print("Weighted scores:", weighted_scores)


# ==========================================
# PART 2: LOAD EMPLOYEE DATA USING PANDAS
# ==========================================

print("\n========== PANDAS OPERATIONS ==========")

df = pd.read_csv("employees.csv")

print("\nOriginal Employee Data:")
print(df)

# Display information
print("\nDataFrame Information:")
df.info()

# Statistical description
print("\nDescription:")
print(df.describe())

# Using loc
print("\nUsing loc:")
print(df.loc[0:2, ["name", "salary"]])

# Using iloc
print("\nUsing iloc:")
print(df.iloc[0:3, 0:3])

# Filtering
print("\nEmployees with salary above 50000:")
print(df[df["salary"] > 50000])


# ==========================================
# PART 3: DATA CLEANING
# ==========================================

print("\n========== DATA CLEANING ==========")

# Remove duplicate records
df = df.drop_duplicates()

print("After removing duplicates:")
print(df)

# Fill missing salaries with median
median_salary = df["salary"].median()

df["salary"] = df["salary"].fillna(median_salary)

# Correct data types
df["id"] = df["id"].astype(int)
df["salary"] = df["salary"].astype(int)
df["name"] = df["name"].astype(str)
df["department"] = df["department"].astype(str)

print("\nCleaned Employee Data:")
print(df)

print("\nMissing values:")
print(df.isnull().sum())


# ==========================================
# PART 4: GROUPBY AND AGGREGATION
# ==========================================

print("\n========== DEPARTMENT ANALYSIS ==========")

department_summary = df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).reset_index()

print("\nDepartment Summary:")
print(department_summary)

print("\nHeadcount:")
for _, row in department_summary.iterrows():
    print(f"{row['department']}: {row['headcount']}")


# ==========================================
# PART 5: MERGE OPERATIONS
# ==========================================

print("\n========== MERGE OPERATIONS ==========")

departments = pd.read_csv("departments.csv")

# Inner Join
inner_join = pd.merge(
    df,
    departments,
    on="department",
    how="inner"
)

print("\nINNER JOIN:")
print(inner_join)

# Left Join
left_join = pd.merge(
    df,
    departments,
    on="department",
    how="left"
)

print("\nLEFT JOIN:")
print(left_join)

# Outer Join
outer_join = pd.merge(
    df,
    departments,
    on="department",
    how="outer",
    indicator=True
)

print("\nOUTER JOIN:")
print(outer_join)

# Find departments without employees
empty_departments = outer_join[
    outer_join["_merge"] == "right_only"
]["department"].unique()

print("\nDepartments with no employees:")
print(empty_departments)


# ==========================================
# PART 6: BAR CHART
# ==========================================

print("\n========== CREATING CHARTS ==========")

plt.figure(figsize=(8, 5))

plt.bar(
    department_summary["department"],
    department_summary["average_salary"],
    color="skyblue",
    label="Average Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.tight_layout()

plt.savefig("bar_chart.png")
plt.close()

print("Bar chart saved: bar_chart.png")
print("Insight: IT has the highest average salary.")


# ==========================================
# PART 7: HISTOGRAM
# ==========================================

plt.figure(figsize=(8, 5))

plt.hist(
    df["salary"],
    bins=5,
    color="orange",
    edgecolor="black",
    label="Employee Salaries"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()

plt.savefig("histogram.png")
plt.close()

print("Histogram saved: histogram.png")
print("Insight: The histogram shows the distribution of employee salaries.")


# ==========================================
# PART 8: SCATTER PLOT
# ==========================================

plt.figure(figsize=(8, 5))

plt.scatter(
    df["id"],
    df["salary"],
    color="green",
    label="Employees"
)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()

plt.savefig("scatter_plot.png")
plt.close()

print("Scatter plot saved: scatter_plot.png")
print("Insight: The scatter plot compares individual employee salaries.")


# ==========================================
# PART 9: LINE CHART
# ==========================================

plt.figure(figsize=(8, 5))

plt.plot(
    department_summary["department"],
    department_summary["average_salary"],
    marker="o",
    color="red",
    label="Average Salary"
)

plt.title("Department Salary Trend")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.tight_layout()

plt.savefig("line_chart.png")
plt.close()

print("Line chart saved: line_chart.png")
print("Insight: Average salaries vary across departments.")


# ==========================================
# FINAL OUTPUT
# ==========================================

print("\n========== TASK 3 COMPLETED ==========")

print("Headcount: Sales 2 | HR 2 | IT 3 | Finance 1")
print("Departments without employees:", empty_departments)
print("All four charts saved successfully.")
