import ctypes

a = "Hello"
address1 = id(a)
print(address1)

a += "World"
address2 = id(a)
print(address2)

# c = "Hello"
# address3 = id(c)
# print(address3)

print(f"Value store in address1 is : {ctypes.cast(address1, ctypes.py_object).value}")

