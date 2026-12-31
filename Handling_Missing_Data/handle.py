import pandas as pd

data ={
    "Name": ["John", None, "Bob", "Eve"],
    "Age": [25, None, 22, 28],
    "City": ['nagpur','mumbai','delhi','agra'],
    "salary": [50000, 60000, 55000, 70000]
}
df = pd.DataFrame(data)
print(df)
# removing rows with missing values using dropna() method
print("After removing rows with missing values:")
df.dropna(axis=0, inplace=True)
print(df)