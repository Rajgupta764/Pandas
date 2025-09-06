# what is describe() function in pandas?
# it is used to see the statistical summary of the dataframe
# statistical summary includes count, mean, std, min, 25%, 50%, 75%, max
# it works only on numerical columns
# it ignores non-numerical columns
# it can be used on the entire dataframe or on a specific column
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
print(df.describe())

# describe on a specific column
# count -> number of non-null values
# mean -> average value
# how to calculate mean -> sum of all values / number of values
# std -> standard deviation -> measure of how spread out the values are from the mean
# how to calculate std -> sqrt(sum((x - mean)^2) / number of values)
# min -> minimum value
# 25% -> 25% of the values are below this value
# 50% -> 50% of the values are below this value
# 75% -> 75% of the values are below this value
# max -> maximum value

# tell me more about std
# std is a measure of how spread out the values are from the mean
# higher the std, the more spread out the values are from the mean
# lower the std, the more close the values are to the mean
# how we calculate the std
# 1. calculate the mean
# 2. calculate the difference between each value and the mean
# 3. square the difference
# 4. calculate the mean of the squared differences
# 5. take the square root of the mean of the squared differences  
