from operations import getOperation, getNumber, calculate

while True:
    operation = getOperation()
    if operation == "exit":
        print("Exit")
        break
    a = getNumber("Enter first number: ")
    b = getNumber("Enter second number: ")
    result = calculate(a, b, operation)
    if result != None:
        print("Result:", result)
