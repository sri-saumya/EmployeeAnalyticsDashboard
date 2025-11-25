# Load both CSVs into Pandas DataFrames.
# Merge them on EmployeeID to create a single DataFrame.
# Average salary per department.
# Total bonus per department.
# Count of employees per department.
# Create a pivot table showing Department as rows and Average Salary & Total Bonus as columns.
# Sort the departments by Average Salary descending.
# Add a new column Experience = Current Year - Joining Year.
# Export the final DataFrame to a new CSV called employee_summary.csv.
# Filter employees with Experience > 5 years and Salary > 60000.

import pandas as pd

emp_df  = pd.read_csv('employees.csv')
sal_df  = pd.read_csv('salaries.csv')

df = pd.merge(emp_df, sal_df, on='EmployeeID', how='inner')

avg_sal_per_dep = df.groupby('Department')['Salary'].mean()
total_bonus_per_dep = df.groupby('Department')['Bonus'].sum()
count_emp_per_dep = df.groupby('Department')['EmployeeID'].count()

pivot = df.pivot_table(
    index='Department',
    values=['Salary', 'Bonus'],
    aggfunc={'Salary': 'mean', 'Bonus': 'sum'}
)
pivot.sort_values(by='Salary',ascending=False)


df['JoiningDate'] = pd.to_datetime(df['JoiningDate'])
df['Experience'] = pd.Timestamp.now().year - df['JoiningDate'].dt.year

pivot.to_csv('pivot.csv')

df = df[(df['Experience']>5) & (df['Salary']>60000)]
print(df)