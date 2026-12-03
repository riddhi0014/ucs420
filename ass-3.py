
import pandas as pd
import numpy as np

# ============================================================
# Q1. CREATE THE DATASET
# ============================================================

data = {
    "Tid": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Refund": ["Yes", "No", "No", "Yes", "No", "No", "Yes", "No", "No", "No"],
    "Marital Status": ["Single", "Married", "Single", "Married", "Divorced",
                       "Married", "Divorced", "Single", "Married", "Single"],
    "Taxable Income": ["125K", "100K", "70K", "120K", "95K",
                       "60K", "220K", "85K", "75K", "90K"],
    "Cheat": ["No", "No", "No", "No", "Yes", "No", "No", "Yes", "No", "Yes"]
}

df = pd.DataFrame(data)

print("\n========== Q1: ORIGINAL DATASET ==========")
print(df)


# ============================================================
# Q2. LOCATE ROWS 0, 4, 7 AND 8
# ============================================================

print("\n========== Q2: SELECTED ROWS ==========")
print(df.iloc[[0, 4, 7, 8]])


# ============================================================
# Q3. NAVIGATE THE DATAFRAME
# ============================================================

# 1. Select rows from index 3 to 7 (inclusive)
print("\n========== Q3.1: ROWS 3 TO 7 ==========")
print(df.iloc[3:8])

# 2. Select rows 4 to 8 and columns 2 to 4 (inclusive)
print("\n========== Q3.2: ROWS 4 TO 8, COLUMNS 2 TO 4 ==========")
print(df.iloc[4:9, 2:5])

# 3. Select all rows and columns 1 to 3 (inclusive)
print("\n========== Q3.3: ALL ROWS, COLUMNS 1 TO 3 ==========")
print(df.iloc[:, 1:4])


# ============================================================
# Q4. READ A CSV FILE AND DISPLAY FIRST FIVE ROWS
# ============================================================

# Keep Iris.csv in the same folder as this Python file
iris_df = pd.read_csv("Iris.csv")

print("\n========== Q4: FIRST FIVE ROWS OF IRIS DATASET ==========")
print(iris_df.head())


# ============================================================
# Q5. DELETE ROW 4 AND COLUMN 3
# ============================================================

# Delete row at index 4 (fifth row)
iris_df = iris_df.drop(index=iris_df.index[4])

# Delete column at position 3 (fourth column)
column_to_delete = iris_df.columns[3]
iris_df = iris_df.drop(columns=column_to_delete)

print("\n========== Q5: DATASET AFTER DELETION ==========")
print(iris_df)


# ============================================================
# Q6. CREATE EMPLOYEE DATASET
# ============================================================

employee_data = {
    "Employee_ID": [101, 102, 103, 104, 105],
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Edward"],
    "Department": ["HR", "IT", "IT", "Marketing", "Sales"],
    "Age": [29, 34, 41, 28, 38],
    "Salary": [50000, 70000, 65000, 55000, 60000],
    "Years_of_Experience": [4, 8, 10, 3, 12],
    "Joining_Date": ["2020-03-15", "2017-07-19", "2013-06-01",
                     "2021-02-10", "2010-11-25"],
    "Gender": ["Female", "Male", "Male", "Female", "Male"],
    "Bonus": [5000, 7000, 6000, 4500, 5000],
    "Rating": [4.5, 4.0, 3.8, 4.7, 3.5]
}

employee_df = pd.DataFrame(employee_data)

# Save original dataset
employee_df.to_csv("employees.csv", index=False)

print("\n========== Q6: EMPLOYEE DATASET ==========")
print(employee_df)


# Q6(a). Shape of DataFrame
print("\n========== Q6(a): SHAPE ==========")
print(employee_df.shape)


# Q6(b). Data types and non-null counts
print("\n========== Q6(b): DATAFRAME INFORMATION ==========")
employee_df.info()


# Q6(c). Descriptive statistics
print("\n========== Q6(c): DESCRIPTIVE STATISTICS ==========")
print(employee_df.describe())


# Q6(d). First 5 rows and last 3 rows
print("\n========== Q6(d): FIRST 5 ROWS ==========")
print(employee_df.head(5))

print("\nLAST 3 ROWS:")
print(employee_df.tail(3))


# Q6(e). Calculate statistics

# i. Average salary
print("\n========== Q6(e)(i): AVERAGE SALARY ==========")
print(employee_df["Salary"].mean())

# ii. Total bonus
print("\n========== Q6(e)(ii): TOTAL BONUS ==========")
print(employee_df["Bonus"].sum())

# iii. Youngest employee's age
print("\n========== Q6(e)(iii): YOUNGEST EMPLOYEE'S AGE ==========")
print(employee_df["Age"].min())

# iv. Highest performance rating
print("\n========== Q6(e)(iv): HIGHEST PERFORMANCE RATING ==========")
print(employee_df["Rating"].max())


# Q6(f). Sort by Salary in descending order
employee_df = employee_df.sort_values(by="Salary", ascending=False)

print("\n========== Q6(f): SORTED BY SALARY ==========")
print(employee_df)


# Q6(g). Add Performance Category column

conditions = [
    employee_df["Rating"] >= 4.5,
    (employee_df["Rating"] >= 4.0) & (employee_df["Rating"] < 4.5),
    employee_df["Rating"] < 4.0
]

categories = ["Excellent", "Good", "Average"]

employee_df["Performance_Category"] = np.select(
    conditions,
    categories
)

print("\n========== Q6(g): PERFORMANCE CATEGORY ==========")
print(employee_df[["Name", "Rating", "Performance_Category"]])


# Q6(h). Identify missing values
print("\n========== Q6(h): MISSING VALUES ==========")
print(employee_df.isnull().sum())


# Q6(i). Rename Employee_ID to ID
employee_df = employee_df.rename(columns={"Employee_ID": "ID"})

print("\n========== Q6(i): RENAMED COLUMN ==========")
print(employee_df.head())


# Q6(j). Find employees

# i. More than 5 years of experience
print("\n========== Q6(j)(i): EXPERIENCE > 5 YEARS ==========")
print(employee_df[employee_df["Years_of_Experience"] > 5])

# ii. Belong to IT department
print("\n========== Q6(j)(ii): IT DEPARTMENT ==========")
print(employee_df[employee_df["Department"] == "IT"])


# Q6(k). Add Tax column (10% of Salary)
employee_df["Tax"] = employee_df["Salary"] * 0.10

print("\n========== Q6(k): TAX COLUMN ==========")
print(employee_df[["Name", "Salary", "Tax"]])


# Q6(l). Save modified DataFrame to a new CSV file
employee_df.to_csv("employees_modified.csv", index=False)

print("\n========== Q6(l): SAVING COMPLETE ==========")
print("Modified dataset saved as employees_modified.csv")
