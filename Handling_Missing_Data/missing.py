import pandas as pd

data ={
    "Name": ["John", None, "Bob", "Eve"],
    "Age": [25, None, 22, 28],
    "City": ['nagpur','mumbai','delhi','agra'],
    "salary": [50000, 60000, 55000, 70000]
}
df = pd.DataFrame(data)
# To finding missing values in the dataframe
# if value is missing the it gives True otherwise False
print(df.isnull())

# To finding missing values in column the dataframe
print(df.isnull().sum())