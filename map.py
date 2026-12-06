# Question 9 – map(), filter(), and reduce()
# Given the list: numbers = [1, 2, 3, 4, 5, 6]
# Write a Python program to:
# 1. Use map() to multiply every number by 2.
# 2. Use filter() to select only even numbers.
# 3. Use reduce() to calculate the sum of all numbers.
# 4. Display all three results.
import math
from functools import reduce

numbers = [1, 2, 3, 4, 5, 6]

result = list(map(lambda x: x * 2, numbers))
print(result)

result = list(filter(lambda x: x % 2 == 0, numbers))
print(result)

result = reduce(lambda x, y: x + y, numbers)
print(result)
