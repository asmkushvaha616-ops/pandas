import pandas as pd
data ={
    "Name": ["John", "Alice", "Bob", "Eve"],
    "Age": [25, 30, 22, 28],
    "City": ['nagpur','mumbai','delhi','agra'],
    "salary": [50000, 60000, 55000, 70000]
}
df = pd.DataFrame(data)
# removing a column from the DataFrame using drop() method
df.drop(columns=["City","salary"], inplace=True)
print(df)