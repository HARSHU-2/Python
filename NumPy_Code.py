# Case Study 1: NumPy – Iris Dataset (15 Marks)
# Questions
# Using the Iris dataset:
# 1. Extract sepal_length and petal_length as NumPy arrays. (3 M)
# 2. Display the first five elements of both arrays. (2 M)
# 3. Calculate the mean and median of sepal length. (4 M)
# 4. Find the maximum and minimum petal length. (3 M)
# 5. Calculate the standard deviation of petal length. (3 M)
# import numpy as np
# import seaborn as sns

# df = sns.load_dataset("iris")
# print(df.head())

# sepal = df["sepal_length"].to_numpy()
# petal = df["petal_length"].to_numpy()
# # print(sepal)
# # print(petal)

# print(sepal[:5])
# print(petal[:5])

# print("Mean: ", np.mean(sepal))
# print("Median: ", np.median(sepal))

# print("Maximum: ", np.max(petal))
# print("Minimum: ", np.min(petal))

# print("Standard Deviation: ", np.std(petal))

# Problem statement:

# A researcher wants to analyse penguin measurements using the Penguinsdataset.

# Questions
# 1. Load the Penguins dataset and convert flipper_length_mm and body_mass_g
# into NumPy arrays. (2 M)
# 2. Display the first 5 elements of both arrays. (2 M)
# 3. Calculate mean and median body mass. (4 M)
# 4. Find maximum and minimum flipper length. (3 M)
# 5. Calculate standard deviation of body mass. (4 M)
# import numpy as np
# import pandas as pd
# import seaborn as sns

# penguins = sns.load_dataset("penguins")

# flipper = penguins["flipper_length_mm"].to_numpy()
# body_mass = penguins["body_mass_g"].to_numpy()

# print(flipper[:5])
# print(body_mass[:5])

# print("Mean: ", np.nanmean(body_mass))
# print("Median: ", np.nanmedian(body_mass))

# print("Maximum: ", np.nanmax(flipper))
# print("Minimum: ", np.nanmin(flipper))

# print("Standard Deviation: ", np.nanstd(body_mass))

# import numpy as np
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt

# # Load Tips dataset using Seaborn
# tips = sns.load_dataset("tips")

# # Q1. Extract total_bill and tip as NumPy arrays
# total_bill = tips["total_bill"].to_numpy()
# tip = tips["tip"].to_numpy()

# print("Total Bill Array:")
# print(total_bill)

# print("Tip Array:")
# print(tip)


# # Q2. Detect missing values in tip and total_bill
# print("Missing values in total_bill:", tips["total_bill"].isnull().sum())
# print("Missing values in tip:", tips["tip"].isnull().sum())


# # Q3. Fill missing tip with median
# median_tip = tips["tip"].median()

# tips["tip"] = tips["tip"].fillna(median_tip)

# print("Tip after filling missing values:")
# print(tips["tip"])


# # Q4. Rank customers by tip percentage
# tips["tip_percentage"] = (tips["tip"] / tips["total_bill"]) * 100

# tips["rank"] = tips["tip_percentage"].rank(ascending=False)

# print(tips[["total_bill", "tip", "tip_percentage", "rank"]])


# # Q5. Scatter plot: total bill vs tip
# plt.scatter(tips["total_bill"], tips["tip"])

# plt.xlabel("Total Bill")
# plt.ylabel("Tip")
# plt.title("Total Bill vs Tip")
# plt.grid(True)

# plt.show()
