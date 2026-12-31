# pd.merge(df1, df2, on="column_name", how="type_of_join")
import pandas as pd

# customers DataFrame
df_customers = pd.DataFrame({
    "customer_id": [1, 2, 3],
    "name": ["John", "Jane", "Bob"]
})

# orders DataFrame
df_orders = pd.DataFrame({
    "customer_id": [1, 2,4],
    "orderAmount":[250,450,350]
})

df_merged = pd.merge(df_customers, df_orders, on="customer_id", how="inner")
print("Inner Join:")
print(df_merged)