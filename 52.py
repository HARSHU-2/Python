# # 2. Using Pandas, perform the following operations: (5 M)
# a. Filter all records where petal_length is greater than 4.5.
# b. Display the filtered records.
# c.Count the number of flowers belonging to each species in filtered dataset
import pandas as pd

# Load Iris dataset
df = pd.read_csv("iris.csv")

print(df.head())
# Load dataset
df = pd.read_csv("iris.csv")

# Filter records
filtered = df[df["petal_length"] > 4.5]

# Display filtered records
print("Filtered Records:")
print(filtered)

# Count flowers species-wise
print("Species Count:")
print(filtered["species"].value_counts())
