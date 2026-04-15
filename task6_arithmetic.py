import pandas as pd
import numpy as np

data = pd.read_csv(r"Z:\Megha\Pandas\Practice\company_data.csv")
df = pd.DataFrame(data)
print(df)

#Find Max age
max_age = df['Age'].max()
print(max_age)
#Find Min age
min_age = df['Age'].min()
print(min_age)
#Find max salary
max_sal = df['Salary'].max()
print(max_sal)
min_sal = df['Salary'].min()
print(min_sal)

#Median Salary
med_salary = df['Salary'].median()
print(med_salary)

#Median Age
med_age = df['Age'].median()
print(med_age)

#Mode performance score
mode_score = df['Performance_Score'].mode()[0]
print(mode_score)

#Range of salary
range_sal = max_sal - min_sal
print(range_sal)