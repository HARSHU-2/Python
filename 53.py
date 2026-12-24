# # 3. Calculate the following statistical measures for all four
# numerical columns using NumPy: (5 M)
# a. Mean
# b. Median
# c. Standard deviation
import numpy as np
import pandas as pd

# Load Iris dataset
df = pd.read_csv("iris.csv")

print(df.head())

# Load dataset
df = pd.read_csv("iris.csv")

# Select numerical columns
data = df[["sepal_length", "sepal_width",
           "petal_length", "petal_width"]]

# Calculate mean
mean = np.mean(data, axis=0)

# Calculate median
median = np.median(data, axis=0)

# Calculate standard deviation
std = np.std(data, axis=0)

# Create DataFrame
result = pd.DataFrame({
    "Mean": mean,
    "Median": median,
    "Standard Deviation": std
}, index=data.columns)

# Display result
print("Statistical Summary:")
print(result)
