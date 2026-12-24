# 1. Convert the sepal_length column of the Iris dataset into a NumPy array.
# Display the first five elements and the shape of the resulting array (2M)
import numpy as np
import pandas as pd

# Load dataset
df = pd.read_csv("iris.csv", header=None)

# Set column names
df.columns = ["sepal_length", "sepal_width",
              "petal_length", "petal_width", "species"]

# Convert into NumPy array
arr = np.array(df["sepal_length"])

# Display first five elements
print("First five elements:")
print(arr[:5])

# Display shape
print("Shape:")
print(arr.shape)
