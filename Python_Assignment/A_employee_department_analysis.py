"""
Section A: Employee & Department Data Analysis (Pandas + Matplotlib)

Reads employees.csv and departments.csv, removes duplicates, sorts by salary,
merges both datasets, counts employees per department, draws a pie chart and
a bar chart, and saves the merged data to an Excel file.
"""

import os

import matplotlib
matplotlib.use("Agg")  # draw charts to files instead of opening a window
import matplotlib.pyplot as plt
import pandas as pd

# Work relative to this script's folder so it runs from anywhere
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------------------------------------------------------
# Step 1: Read CSV Files
# ---------------------------------------------------------------
# skipinitialspace=True removes the space after the comma in departments.csv
# (e.g. "1, IT" -> "IT")
employees = pd.read_csv(os.path.join(BASE_DIR, "employees.csv"))
departments = pd.read_csv(os.path.join(BASE_DIR, "departments.csv"),
                          skipinitialspace=True)

print("Step 1: Read CSV Files")
print("\nEmployees:")
print(employees)
print("\nDepartments:")
print(departments)

# ---------------------------------------------------------------
# Step 2: Remove Duplicates
# ---------------------------------------------------------------
print("\nStep 2: Remove Duplicates")
print("Duplicate rows found:", employees.duplicated().sum())
employees = employees.drop_duplicates()
departments = departments.drop_duplicates()
print(employees)

# ---------------------------------------------------------------
# Step 3: Sort Data by Salary (Descending)
# ---------------------------------------------------------------
print("\nStep 3: Sort Data by Salary (Descending)")
employees = employees.sort_values(by="Salary", ascending=False)
print(employees)

# ---------------------------------------------------------------
# Step 4: Merge DataFrames
# ---------------------------------------------------------------
# Join on the common column DeptID to add the department name
print("\nStep 4: Merge DataFrames")
merged = pd.merge(employees, departments, on="DeptID")
print(merged)

# ---------------------------------------------------------------
# Step 5: Department-wise Employee Count
# ---------------------------------------------------------------
print("\nStep 5: Department-wise Employee Count")
dept_count = merged["Department"].value_counts()
print(dept_count)

# ---------------------------------------------------------------
# Step 6: Create Pie Chart
# ---------------------------------------------------------------
plt.figure(figsize=(6, 6))
plt.pie(dept_count, labels=dept_count.index, autopct="%1.1f%%", startangle=90)
plt.title("Department-wise Employee Distribution")
pie_path = os.path.join(OUTPUT_DIR, "A_pie_chart.png")
plt.savefig(pie_path, dpi=150, bbox_inches="tight")
plt.close()
print("\nStep 6: Pie chart saved as", os.path.basename(pie_path))

# ---------------------------------------------------------------
# Step 7: Create a Bar Chart of Name vs Salary
# ---------------------------------------------------------------
plt.figure(figsize=(9, 5))
bars = plt.bar(merged["Name"], merged["Salary"], color="steelblue")
plt.bar_label(bars)  # write each salary on top of its bar
plt.title("Salary of Each Employee")
plt.xlabel("Name")
plt.ylabel("Salary")
bar_path = os.path.join(OUTPUT_DIR, "A_bar_chart.png")
plt.savefig(bar_path, dpi=150, bbox_inches="tight")
plt.close()
print("Step 7: Bar chart saved as", os.path.basename(bar_path))

# ---------------------------------------------------------------
# Step 8: Save Merged DataFrame in Excel file
# ---------------------------------------------------------------
excel_path = os.path.join(OUTPUT_DIR, "merged_employees.xlsx")
merged.to_excel(excel_path, index=False)
print("Step 8: Merged data saved as", os.path.basename(excel_path))
