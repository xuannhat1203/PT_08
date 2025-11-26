numbers = [3, 5, 3, 8, 2, 9, 5, 10, 1, 8]

even_numbers = [x for x in numbers if x % 2 == 0]
print(even_numbers)  

tupleType = tuple(even_numbers)
print(tupleType)

d = {i: numbers[i] for i in range(len(numbers))}
print(d)

s = set(numbers)
removed_duplicates = len(numbers) - len(s)
print(s)