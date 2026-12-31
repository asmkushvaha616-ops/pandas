# filling missing values using fillna() method
# fill al missing vlues with a same value
from statistics import mean

import pandas as pd

data ={
    "Name": ["John", None, "Bob", "Eve"],
    "Age": [25, None, 22, 28],
    "City": ['nagpur',None,'delhi','agra'],
    "salary": [50000, None, 55000, 70000]
}
df = pd.DataFrame(data)
print(df)

print("After filling missing values with a same value:")
df["Age"]=df["Age"].fillna(0, inplace=True)
df["Name"]=df["Name"].fillna("Unknown", inplace=True)
df["City"]=df["City"].fillna("Unknown", inplace=True)
df["salary"]=df["salary"].fillna(0, inplace=True)
print(df)

# filling missing values with mean of the column
print("After filling missing values with mean of the column:")
df["Age"]=df["Age"].fillna(df["Age"].mean(), inplace=True)
print(df)