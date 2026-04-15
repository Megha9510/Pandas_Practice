import pandas as pd
#Load a comma separated file (CSV file) into a DataFrame:

df = pd.read_csv(r"C:\Users\S16\Downloads\annual-enterprise-survey-2024-financial-year-provisional.csv")
#print(df)
#print(df.to_string())# to print the entire DataFrame.

#The number of rows returned is defined in Pandas option settings.
#You can check your system's maximum rows with the pd.options.display.max_rows statement.
#Example
#====Check max rows==========
print(pd.options.display.max_rows)

#In my system the number is 60, which means that if the DataFrame contains more than 60 rows, the print(df) statement will return only the headers and the first and last 5 rows.
#You can change the maximum rows number with the same statement.

pd.options.display.max_rows = 9999
df1 = pd.read_csv(r"C:\Users\S16\Downloads\annual-enterprise-survey-2024-financial-year-provisional.csv")
print(df1)
