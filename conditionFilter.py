# Filter the dataframe based on a condition
# For example, filter the dataframe to get only the rows where Age is greater than 21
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
# filter the dataframe to get only the rows where Age is greater than 21
df=df[df["Age"]>21]
df=df[df["Salary"]>55000]
print(df)

# explain the code
# df["Age"]>21 -> this will return a boolean series
# df[df["Age"]>21] -> this will return a new dataframe with only the rows where Age is greater than 21

# you can use multiple conditions
# df[(df["Age"]>21) & (df["Salary"]>55000)]
# & -> and
# | -> or
# list we use []
# tuple we use ()
# set we use {}
# dictionary we use {}
print(df[(df["Age"]>21) & (df["Salary"]>55000)])
# how can we use multiple conditions
# df[(df["Age"]>21) & (df["Salary"]>55000)]
# df[(df["Age"]>21) | (df["Salary"]>55000)]
# df[(df["Age"]>21) & (df["Salary"]>55000) & (df["City"]=="Mumbai")]
# df[(df["Age"]>21) | (df["Salary"]>55000) | (df["City"]=="Mumbai")]
# df[(df["Age"]>21) & (df["Salary"]>55000) | (df["City"]=="Mumbai")]
# df[(df["Age"]>21) | (df["Salary"]>55000) & (df["City"]=="Mumbai")]
# precedence of & is higher than | so the second condition will be evaluated first

# how we can select specific columns
# df[["Name","Age"]]
print(df[["Name","Salary"]])