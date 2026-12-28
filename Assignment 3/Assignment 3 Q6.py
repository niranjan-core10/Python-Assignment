import sys

# Accept input from user
x = input ("Enter a value: ")

# Display data type
print("Data type:", type(x))

# Display memory address
print("Memory address:", id(x))

# Display size in bytes
print("Size in bytes:", sys.getsizeof(x))
