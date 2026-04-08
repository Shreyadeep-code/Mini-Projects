import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv(r'C:\Users\SHREYA\Desktop\Mini Projects\data.csv')
print(df.head())
print(df.isnull().sum())# givees total number of missing values in each column
#df.drop_duplicates(inplace=True)
print(df.loc[(df['UnitPrice']>40)])



