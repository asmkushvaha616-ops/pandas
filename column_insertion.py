import pandas as pd

data ={
    "Name": ["John", "Alice", "Bob", "Eve"],
    "Age": [25, 30, 22, 28],
    "City": ['nagpur','mumbai','delhi','agra']

}

df = pd.DataFrame(data)
# column insertion at any position in the DataFrame
df["bonus"] = [1000, 2000, 1500, 2500]

# column insertion at a fix location in the DataFrame using insert() method
df.insert(2, "salary", [50000, 60000, 55000, 70000])
print(df)