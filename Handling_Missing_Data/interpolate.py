# interpilation is a method of filling missing values in a dataset by estimating the missing values based on the existing data. In pandas, you can use the `interpolate()` method to perform interpolation on a DataFrame or Series.
# its preserve data integrity
# smooth trends 
# avoid data loss

# type of interpolation
# linear interpolation
# polynomial interpolation
# spline interpolation
# cubic interpolation
# time interpolation


import pandas as pd
data = {
    "Time":[1,2,3,4,5],
    "value":[10,20,None,40,50]
    
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

print("After linear interpolation:")
df["value"]=df["value"].interpolate(method="linear", inplace=True)
print(df)