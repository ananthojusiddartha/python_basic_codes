# Practice Program 1: Simple Calculator
# Uses: Variables, Functions, If/Else, Input

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b

def calculator():
    print("=== Simple Calculator ===\n")
    
    # Get numbers from user
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    
    # Get operation
    print("\nOperations: +, -, *, /")
    operation = input("Choose operation: ")
    
    # Perform calculation
    if operation == "+":
        result = add(num1, num2)
    elif operation == "-":
        result = subtract(num1, num2)
    elif operation == "*":
        result = multiply(num1, num2)
    elif operation == "/":
        result = divide(num1, num2)
    else:
        result = "Invalid operation!"
    
    print(f"\nResult: {num1} {operation} {num2} = {result}")

# Run the calculator
calculator()
