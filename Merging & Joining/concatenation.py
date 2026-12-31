"""
vertically (row-wise)
horizontally(column-wise)

pd.concat([df1, df2], axis=0, ignore_index=True)

"""
import pandas as pd


df_Region1 = pd.DataFrame({
    "customerID":[1,2],
    "name":["gopal","shyam"]
})

df_Region2 = pd.DataFrame({
    "customerID":[1,2],
    "name":["Ram","sita"]
})

# concatinating vertically
df_concatenated = pd.concat([df_Region1, df_Region2], axis=0, ignore_index=True)
print("Concatenated DataFrame:")
print(df_concatenated)