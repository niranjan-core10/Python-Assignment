from functools import reduce

numbers = [10, 25, 5, 40, 15]

result = reduce(lambda a, b: a if a < b else b, numbers)

print(result)
