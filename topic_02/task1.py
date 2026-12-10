def discriminant(a, b, c):
    return b ** 2 - 4 * a * c

def findRoots(a, b, c):
    d = discriminant(a, b, c)
    print("Discriminant:", d)
    if d > 0:
        x1 = (-b + d ** 0.5) / (2 * a)
        x2 = (-b - d ** 0.5) / (2 * a)
        print("Two roots: x1 =", x1, " x2 =", x2)
    elif d == 0:
        x = -b / (2 * a)
        print("One root: x =", x)
    else:
        print("No roots")

a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))
findRoots(a, b, c)
