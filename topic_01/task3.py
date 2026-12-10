def discriminant(a, b, c):
    return b ** 2 - 4 * a * c

a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))
print("Discriminant:", discriminant(a, b, c))
