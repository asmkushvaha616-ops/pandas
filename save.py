import pandas as pd

data ={
    "Name": ["John", "Alice", "Bob", "Eve"],
    "Age": [25, 30, 22, 28],
    "City": ['nagpur','mumbai','delhi','agra']

}
df = pd.DataFrame(data)
print(df)

print(df.info())
# save this data to a separate file known as output.csv
# df.to_csv("output.csv", index=False)
# df.to_json("output.json", index=False)
# df.to_excel("output.xlsx", index=False)