# Input two numbers
Number1 = int(input("Enter First Number: "))
Number2 = int(input("Enter Second Number: "))
operation = input("Enter the operation (+, -, *, /): ")

if operation == "+":
    result = Number1 + Number2
    print(f"{Number1} + {Number2} = {result}")
elif operation == "-":
    result = Number1 - Number2
    print(f"{Number1} - {Number2} = {result}")
elif operation == "*":
    result = Number1 * Number2
    print(f"{Number1} * {Number2} = {result}")
elif operation == "/":
    if Number2 != 0:
        result = Number1 / Number2
        print(f"{Number1} / {Number2} = {result}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation. Please enter +, -, *, or /.")
