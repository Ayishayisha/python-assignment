import pandas as pd
data = pd.read_csv('Products.csv')
print(data.head())
print(data.tail())
print(data.shape)
print(data.describe())
print(data.loc[0:5])
print(data.iloc[0:5, 0:2])
