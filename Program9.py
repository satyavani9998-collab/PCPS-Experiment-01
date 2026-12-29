def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

ch = int(input("Enter choice: "))

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if ch == 1:
    print("Result:", add(a, b))
elif ch == 2:
    print("Result:", sub(a, b))
elif ch == 3:
    print("Result:", mul(a, b))
elif ch == 4:
    if b != 0:
        print("Result:", div(a, b))
    else:
        print("Division is not possible")
else:
    print("Invalid choice")
