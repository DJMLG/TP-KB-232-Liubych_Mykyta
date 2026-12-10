operators = ["+", "-", "*", "/", "^"]

def getPriority(operator):
    if operator == "+" or operator == "-":
        return 1
    if operator == "*" or operator == "/":
        return 2
    if operator == "^":
        return 3
    return 0

def toRpn(expression):
    output = []
    stack = []
    number = ""
    for char in expression:
        if char.isdigit() or char == ".":
            # collect all digits of the number
            number += char
        else:
            if number != "":
                output.append(number)
                number = ""
            if char == "(":
                stack.append(char)
            elif char == ")":
                while stack[-1] != "(":
                    output.append(stack.pop())
                stack.pop()
            elif char in operators:
                while len(stack) > 0 and getPriority(stack[-1]) >= getPriority(char):
                    output.append(stack.pop())
                stack.append(char)
    if number != "":
        output.append(number)
    while len(stack) > 0:
        output.append(stack.pop())
    return output

def calculate(rpn):
    stack = []
    for item in rpn:
        if item in operators:
            b = stack.pop()
            a = stack.pop()
            if item == "+":
                stack.append(a + b)
            elif item == "-":
                stack.append(a - b)
            elif item == "*":
                stack.append(a * b)
            elif item == "/":
                stack.append(a / b)
            elif item == "^":
                stack.append(a ** b)
        else:
            stack.append(float(item))
    return stack[0]

def main():
    expression = input("Please enter expression: ")
    rpn = toRpn(expression)
    print("Reverse Polish notation: " + " ".join(rpn))
    print("Result: " + str(calculate(rpn)))

if __name__ == "__main__":
    main()
