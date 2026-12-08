# Student Performance Analysis
import numpy as np

Students = np.array(["Sneha", "Minakshi", "Darshana", "Dev", "Harshit"])
print(Students)

marks = np.array([
    [15, 43, 44, 75, 72],
    [45, 35, 85, 98, 12],
    [56, 89, 57, 63, 72],
    [78, 85, 96, 88, 82],
    [59, 65, 74, 72, 81]
])

# Student-wise average
stud_avg = marks.mean(axis=0)
print(stud_avg)

# Number of failed students
failed = (marks < 40).sum(axis=1)
print(failed)

# Students needs support
sup = Students[stud_avg < 50]
print(sup)

# Highest marks in each subject
high = marks.max(axis=0)
print(high)

# Lowest marks in each subject
low = marks.min(axis=0)
print(low)

# Find the total marks obtained by each students
total_marks = marks.sum(axis=1)
print("Total Marks:", total_marks)
for i in range(len(Students)):
    print(Students[i], total_marks[i])

# Identify students scoring above 75% average
stud_avg = marks.mean(axis=1)
print("Student averages:", stud_avg)
top_student = Students[stud_avg > 75]
print("Students scoring above 75% average:", top_student)

# Add grace marks without allowing any marks to exceed 100
