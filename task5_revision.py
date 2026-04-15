import pandas as pd
import numpy as np

df = pd.read_csv(r"Z:\Megha\Pandas\Practice\mild_unclean_sales_data.csv")
df1 = pd.DataFrame(df)
print(df1)

print(df1.head(10))
print(df1.tail(10))
print(df1.info())

df1['CustomerName'] = df1['CustomerName'].str.strip().str.capitalize()
print(df1)

df1['Category'] = df1['Category'].str.capitalize()
print(df1)

x = df1['Price'].mean()
print(x)

df1.fillna({'Price': x}, inplace=True)
print(df1)
df1['Price'] = df1['Price'].round(2)
print(df1)

df1['City'] = df1['City'].str.strip().str.capitalize()
print(df1)

y = df1['City'].mode()[0]
print(y)

df1['City'] = df1['City'] 