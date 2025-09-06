# adding columns in the data set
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
df["Total Salary"]=df["Salary"]+df["Experience"]
print(df) 

df["Bonus"]=df["Salary"]*0.1
print("salary after bonus")
print(df)

# how to delete a column
# df.drop("Bonus",axis=1,inplace=True)  # axis=1 -> column, axis=0 -> row
# print("after deleting the bonus column")
# print(df)
df.drop(columns=["Bonus"],inplace=True)
print("after deleting the bonus column")
print(df)

# use insert method to add a column at a specific position
df.insert(0,"employee_id",[101,102,103,104])
print("after adding employee id column") 
print(df)

# how we can update a coulumn in the dataframe
df["Name"]=[101,102,103,104]
print("after updating the name column")
print(df)

# use loc to update a specific value in the dataframe
df.loc[0,"Name"]="Raj"
print("after updating the name column")
print(df)
