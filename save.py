import pandas as pd

# create a dataframe
# inserting 20 data in the form of dictionary
data={
    "Name":["Raj","Amit","Sita","Gita"],
    "Age":[21,22,20,23],
    "Gender":["M","M","F","F"],
    "City":["Delhi","Mumbai","Bangalore","Chennai"],
    "State":["Delhi","Maharashtra","Karnataka","Tamil Nadu"],
    "Country":["India","India","India","India"],
    "Pincode":[110001,400001,560001,600001],
    "Salary":[50000,60000,55000,65000],
    "Experience":[1,2,3,4]
}

df=pd.DataFrame(data)
print(df) 
# save the data to a csv file
df.to_csv("Data.csv",index=False)
# why index=False -> to avoid the index column in the csv file
# to excel file
# why it throws error -> pip install openpyxl
# save the data to an excel file
df.to_excel("Data.xlsx",index=False)

# why we use head and tail -> to see the first 5 and last 5 rows of the dataframe
print(df.head(2)) # first 2 rows
print(df.tail(2)) # last 2 rows

# what is info method -> to see the summary of the dataframe
print("the info of the dataframe is:")
print(df.info())