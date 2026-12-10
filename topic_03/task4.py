def findInsertPosition(sortedList, value):
    position = 0
    for item in sortedList:
        if value > item:
            position += 1
        else:
            break
    return position

numbers = [1, 3, 5, 7, 9]
print("Sorted list:", numbers)
value = int(input("Enter new number: "))
position = findInsertPosition(numbers, value)
print("Insert position:", position)
numbers.insert(position, value)
print("List after insert:", numbers)
