import pandas as pd
#===========BASIC========================

#===========Dataframe========================
#Create a dataset of cars and its model years:

cars = {'Brand': ['Mercedes', 'Honda', 'Hyundai', 'Volkswagen', 'Toyota'],
        'Year': [2012, 2019, 2021, 2016, 2018]
}
df = pd.DataFrame(cars)
print(df)

#==============Series=====================
#Create a series for cars:
cars1 = ['Mercedes', 'Honda', 'Hyundai', 'Toyota', 'BMW']
df1 = pd.Series(cars1)
print(df1)

#If you want to make your own index number:
#there are 2 ways:
#Way1:
cars2 = ['Mercedes', 'Honda', 'Hyundai', 'Toyota', 'BMW']
df2 = pd.Series(cars2, index= ['a', 'b', 'c', 'd', 'e'])
print(df2)

#Way2:
cars3 = {'a': 'Mercedes', 'b': 'Honda', 'c': 'Hyundai', 'd': 'Toyota', 'e': 'BMW'}
df3 = pd.Series(cars3)
print(df3)
print(df3.loc['e'])

#Make  dataframe of 4 columns: name, age, city & phone number:
profile = {'Name': ['Megha', 'Asha', 'Subha', 'Riti', 'Mehek'],
           'Age': [30, 28, 22, 35, 34],
           'City': ['Delhi', 'Rajkot', 'Ahmedabad', 'Mumbai', 'Rajkot'],
           'Phone Number': [9345437982, 9762365387, 9125437869, 9135873901, 9802345060]


}
df_profile = pd.DataFrame(profile)
print(df_profile)
print(df_profile.loc[0])


