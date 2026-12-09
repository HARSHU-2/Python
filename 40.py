# Healthcare Analysis
# columns: Patient 1, patient 2 and patient 3
# row: three illustrative timings readings of heart rate
import numpy as np

heart_rate = np.array([
    [72, 80, 85],
    [76, 72, 84],
    [82, 85, 90]
])

# average heart rate of each patient
print(heart_rate.mean(axis=0))

# Highest heart rate for each patient
print(heart_rate.max(axis=0))

# Readings Above threshold 80
print(heart_rate > 80)
