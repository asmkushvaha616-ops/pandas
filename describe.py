import pandas as pd

df = pd.read_csv("C:\\Users\\ESC\\OneDrive\\Desktop\\pyhon_collection\\Pandas\\delivery_eta_data (1).csv")
print(df)
print("Descriptive statistics of the dataset:")
# print(df.describe())
print("Shape of the dataset:")
print(df.shape)
print("Columns in the dataset:")
print(df.columns)

column = df["delivery_time_min"]
print(column)
