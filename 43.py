import numpy as np
marks = np.array([
    [78, 82, 72, 86],
    [65, 70, 72, 75],
    [88, 92, 85, 74],
    [35, 55, 42, 63]
])
print(marks)

import pandas as pd
data = {
    "Python": [78, 82, 72, 86],
    "DSA": [38, 70, 72, 75],
    "ADBMS": [88, 92, 85, 74],
    "NT": [35, 55, 42, 63]
}
df = pd.DataFrame(data)
print(df)

import pandas as pd
marks = pd.Series([78, 82, 72, 86],
                  index=["Neha", "Rohit", "Swara", "Reva"]
                  )
print(marks)
print(marks.mean())
print(marks.max())
print(marks.min())
print(marks.sum())

import pandas as pd
data = {
    "Name": ["Neha", "Rohit", "Swara", "Reva"],
    "Python": [78, 82, 72, 86],
    "DSA": [38, 70, 72, 75],
    "ADBMS": [88, 92, 85, 74],
    "NT": [35, 55, 42, 63]
}
df = pd.DataFrame(data)
print(df)
print(df.shape)
print(df.columns)
print(df.index)
print(df.size)
print(df.dtypes)

# Selecting rows and columns
# 1. Selecting one column
print(df["Name"])

# 2. Selecting rows
print(df.loc[3])
print(df.loc[1:3])  # to select multiple rows
print(df.loc[1:2])
print(df.loc[0, "Python"])

# Basic operations on data frame
# Add a new column
df["Total"] = df["Python"] + df["DSA"] + df["ADBMS"] + df["NT"]
print(df)
print(df.shape)

# Calculate average
df["Average"] = df[["Python", "DSA", "ADBMS", "NT"]].mean(axis=1)
print(df)

# Rename a Column
df.rename(columns={"NT": "Net Tech"}, inplace=True)
print(df)

# Delete a column
df.drop(columns=["Average"], inplace=True)
print(df)
