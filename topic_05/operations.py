from functions import add, subtract, multiply, divide

def getOperation():
    return input("Choose operation (+, -, *, /) or exit: ")

def getNumber(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Error: please enter a number")

def calculate(a, b, operation):
    match operation:
        case "+":
            return add(a, b)
        case "-":
            return subtract(a, b)
        case "*":
            return multiply(a, b)
        case "/":
            return divide(a, b)
        case _:
            print("Unknown operation")
            return None
