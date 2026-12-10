numbers = [5, 1, 4]
print("Start list:", numbers)

numbers.append(3)
print("append(3):", numbers)

numbers.extend([7, 2])
print("extend([7, 2]):", numbers)

numbers.insert(0, 10)
print("insert(0, 10):", numbers)

numbers.remove(4)
print("remove(4):", numbers)

numbers.sort()
print("sort():", numbers)

numbers.reverse()
print("reverse():", numbers)

numbersCopy = numbers.copy()
print("copy():", numbersCopy)

numbers.clear()
print("clear():", numbers)
print("copy after clear():", numbersCopy)
