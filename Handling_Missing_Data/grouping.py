import pandas as pd

data ={
    "name": ["John", "varun", "Bob", "Eve","marun"],
    "age": [28,34 , 22,34, 28],  
    "salary": [50000, 60000, 45000, 52000,480000]
}

df=pd.DataFrame(data)
# grouping the DataFrame by age and calculating the sum of salary for each group    

grouped = df.groupby("age")["salary"].sum()
print(grouped)

# grouping the DataFrame by age and name
grouped_name_age = df.groupby(["age", "name"])["salary"].sum()

"""
df.groupby("age")
age = 22 =[45000]
age = 28 =[50000,480000]
age = 34 =[60000,52000]

[salary].sum()
age = 22 =[45000]
age = 28 =[50000,480000]=530000
age = 34 =[60000,52000]=112000
"""