import pandas as pd

data ={
    "Name": ["John", "Alice", "Bob", "Eve"],
    "Age": [25, 30, 22, 28],
    "City": ['nagpur','mumbai','delhi','agra'],
    "salary": [50000, 60000, 55000, 70000]
}
df = pd.DataFrame(data)

# updating the age of john
df.loc[0,"Age"]=29

# updating salary by 5% for all employees
df["salary"] = df["salary"] *1.05
print(df)