# Math: Accept a number and display its square root and factorial.
# Random: Generate a random number between 1 and 100.
# map, filter, reduce: Given [1, 2, 3, 4, 5, 6], use:
# - map() to multiply each number by 2.
# - filter() to display even numbers.
# - reduce() to calculate the sum.
import math, random
from functools import reduce

number = int(input("Enter a number:"))
print(math.sqrt(number))
print(math.factorial(number))
print(random.randint(1, 100))

numbers = [1, 2, 3, 4, 5, 6]

result = list(map(lambda x: x * 2, numbers))
print(result)

result = list(filter(lambda x: x % 2 == 0, numbers))
print(result)

result = reduce(lambda x, y: x + y, numbers)
print(result)
