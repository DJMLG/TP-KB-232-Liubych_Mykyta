def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: division by zero")
        return None

def getNumber(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Error: please enter a number")

while True:
    operation = input("Choose operation (+, -, *, /) or exit: ")
    if operation == "exit":
        print("Exit")
        break
    a = getNumber("Enter first number: ")
    b = getNumber("Enter second number: ")
    match operation:
        case "+":
            result = add(a, b)
        case "-":
            result = subtract(a, b)
        case "*":
            result = multiply(a, b)
        case "/":
            result = divide(a, b)
        case _:
            print("Unknown operation")
            continue
    if result != None:
        print("Result:", result)
