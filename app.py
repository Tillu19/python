# calculator.py

print("Simple Calculator (+, -, *, /, %)")

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /, %): ")

if op == "+":
    print("Result:", x + y)
elif op == "-":
    print("Result:", x - y)
elif op == "*":
    print("Result:", x * y)
elif op == "/":
    print("Result:", "Error! Division by zero." if y == 0 else x / y)
elif op == "%":
    print("Result:", "Error! Division by zero." if y == 0 else x % y)
else:
    print("Invalid Operator")

