import pandas as pd 
# read data from the csv file
df=pd.read_csv("heart.csv")

# read the data from the excel file
df_excel=pd.read_excel("heart.xlsx")
print(df.head())
print(df_excel.head())