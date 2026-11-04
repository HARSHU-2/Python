# sum of first 10 even numbers
def even_sum():
    total = 0
    for i in range(2, 21, 2):
        total += i
    return total


print(even_sum())
