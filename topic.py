""""
how big your dataset is
what are the name of the columns
what is the data type of each column

"""
import pandas as pd
# create a dataframe  
df=pd.DataFrame({
  "Name":["Raj","Amit","Sita","Gita"],
  "Age":[21,22,20,23],
  "Gender":["M","M","F","F"],
  "City":["Delhi","Mumbai","Bangalore","Chennai"],
  "State":["Delhi","Maharashtra","Karnataka","Tamil Nadu"],
  "Country":["India","India","India","India"],
  "Pincode":[110001,400001,560001,600001],
  "Salary":[50000,60000,55000,65000],
  "Experience":[1,2,3,4]
})
print(df)
print("Shape of the dataframe:", df.shape)
print("Columns in the dataframe:", df.columns)
print("Data types of each column:", df.dtypes)

# explain each column
# shape -> (number of rows, number of columns)
# columns -> name of the columns
# dtypes -> data type of each column


# about interpolation method
# interpolation method is used to fill the missing values in the dataframe    
# we we can use different methods to fill the missing values
# method 1 -> fillna() -> fill the missing values with a specific value
# use interpolation method to fill the missing values
# method 2 -> interpolate() -> fill the missing values with the mean, median, mode(data)
# why we use interpolation method -> to fill the missing values in the dataframe

# use the interepolation method to fill the missing values
df.interpolate(method='linear', inplace=True) 
print("after using interpolation method")
print(df)