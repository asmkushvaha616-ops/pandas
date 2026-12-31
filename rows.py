# head () and tail () functions are used to view the first few rows and last few rows of a DataFrame, respectively. By default, head() returns the first 5 rows, while tail() returns the last 5 rows. You can specify the number of rows to return by passing an integer argument to these functions.
import pandas as pd
df = pd.read_json("sample_data.json")

print("display the first 10 rows of the DataFrame:")
print(df.head(10))

print("\ndisplay the last 10 rows of the DataFrame:")
print(df.tail(10))