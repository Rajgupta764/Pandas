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
# print(df)
# how to update a column in the dataframe
df["Salary"]=df["Salary"]+5000
# print(df)

# use loc to update a specific value in the dataframe
df.loc[0,"Salary"]=70000
# print(df)

df.insert(0,"employee_id",[101,102,103,104])
print("after adding employee id column")
# print(df)

df["Name"]=df["Salary"]*2
print("after updating the name column")
# print(df)

# how to add bonus column
df["Bonus"]=df["Salary"]*0.1
print("after adding bonus column")
# print(df)

# UPDATE THE NAME COLUMN TO EMPLOYEE NAME
df["Name"]=["Raj","Amit","Sita","Gita"]
print(df)
