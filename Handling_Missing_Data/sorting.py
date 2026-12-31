import pandas as pd
data = {
    "name": ["John", "Alice", "Bob", "Eve"],
    "age": [25, 30, 22, 28],
    "salary": [50000, 60000, 55000, 70000]

}
df= pd.DataFrame(data)
print(df)

print("After sorting the DataFrame by age in ascending order:")
df.sort_values(by="age", ascending=True, inplace=True)
print(df)
print("After sorting the DataFrame by age and salary in ascending order:")
df.sort_values(by=["age", "salary"], ascending=[True,False], inplace=True)
print(df)