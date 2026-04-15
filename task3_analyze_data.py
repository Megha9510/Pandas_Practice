import pandas as pd

pd.options.display.max_rows = 30
df = pd.read_csv(r"Z:\Megha\Pandas\Practice\50_records_data.csv")
print(df)

# Viewing the Data
# One of the most used method for getting a quick overview of the DataFrame, is the head() method.
# The head() method returns the headers and a specified number of rows, starting from the top.
print(df.head(10))
#if the number of rows is not specified, the head() method will return the top 5 rows.
#There is also a tail() method for viewing the last rows of the DataFrame.
print(df.tail())
#The DataFrames object has a method called info(), that gives you more information about the data set.
print(df.info())