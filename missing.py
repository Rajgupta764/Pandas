# how we can find out the missing data in the dataset
import pandas as pd
df=pd.read_csv("heart.csv")
print(df.isnull().sum())

# how to delete the missing data
# df.dropna(inplace=True) # inplace=True -> to make the changes in the original dataframe
# print("after deleting the missing data")
# print(df) 

# how to fill the missing data
df.fillna(0,inplace=True) # fill the missing data with 0
print("after filling the missing data")
print(df)

# fill data with mean value of the column
# df["chol"].fillna(df["chol"].mean(),inplace=True)
# print(df)


# what are the uses of interpolation