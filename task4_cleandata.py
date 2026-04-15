import pandas as pd

df = pd.read_csv(r"Z:\Megha\Pandas\Practice\unclean_data_50_records.csv")
print(df)
newdf = df.dropna()
print(newdf)

#By default, the dropna() method returns a new DataFrame, and will not change the original.

#If you want to change the original DataFrame, use the inplace = True argument:
df.dropna(inplace=True)
print(df)

df.to_csv(r"Z:\Megha\Pandas\Practice\unclean_data_50_records.csv")