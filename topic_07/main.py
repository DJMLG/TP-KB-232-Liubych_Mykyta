from calculator import Calculator

def getNumber(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Error: please enter a number")

calculator = Calculator()
while True:
    operation = input("Choose operation (+, -, *, /) or exit: ")
    if operation == "exit":
        print("Exit")
        break
    a = getNumber("Enter first number: ")
    b = getNumber("Enter second number: ")
    match operation:
        case "+":
            result = calculator.add(a, b)
        case "-":
            result = calculator.subtract(a, b)
        case "*":
            result = calculator.multiply(a, b)
        case "/":
            result = calculator.divide(a, b)
        case _:
            print("Unknown operation")
            continue
    if result != None:
        print("Result:", result)
