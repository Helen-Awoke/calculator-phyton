# Simple calculator by phyton--------
while True:
    # Ask the user for operation
    operation = input("Choose operation (+, -, *, /) or 'q' to quit: ")

    if operation == 'q':
        print("Goodbye!")
        break  

    # Ask the user for two numbers
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Please enter only numbers.")
        continue  

    # Perform calculation and show result
    if operation == "+":
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
    elif operation == "-":
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
    elif operation == "*":
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
        else:
            print("Error! Division by zero.")
    else:
        print("Invalid operation. Please choose +, -, *, /, or 'q'.")