# Menu-Style Calculator 
# Function to perform Addition
def addition(a,b):
    return a + b
# Function to perform Subtraction
def subtraction(a,b):
    return a - b
# Function to perform Multiplication
def multiplication(a,b):
    return a * b
# Function to perform Division
def division(a,b):
    # Check whether the second number is zero
    if b == 0:
        print("Error! Division by zero is not allowed.")
    else:
        print("Division Result:", a / b)
# Function to perform Modulus
def modulus(a,b):
    # Check whether the second number is zero
    if b == 0:
        print("Error! Modulus by zero is not allowed.")
    else:
        print("Modulus Result:", a % b)
# Function to perform Power Calculation
def power(a,b):
    return a ** b
# Function to calculate Factorial
def factorial(n):
    # Factorial is not defined for negative numbers
    if n < 0:
        print("Error! Factorial of a negative number is not possible.")
    else:
        fact = 1
        # Calculate factorial using a for loop
        for i in range(1, n + 1):
            fact = fact * i
        # Display the factorial result
        print("Factorial Result:", fact)
# Main Program
# Use while loop to display the menu repeatedly
# Use while loop to display the menu repeatedly
while True:
    # Display calculator menu
    print("\n===== MENU STYLE CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power Calculation")
    print("7. Factorial Calculation")
    print("8. Exit")
    # Get the user's menu selection
    choice = input("Enter your choice (1-8): ")
    # Use match-case to perform the selected operation
    match choice:
        # Case 1: Addition
        case "1":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            # Nested if-else conditions to validate the numbers
            if a >= 0:
                if b >= 0:
                    print("Addition Result:", addition(a, b))
                else:
                    print("Addition Result:", addition(a, b))
            else:
                print("Addition Result:", addition(a, b))
        # Case 2: Subtraction
        case "2":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            # Call subtraction function and display result
            print("Subtraction Result:", subtraction(a, b))
        # Case 3: Multiplication
        case "3":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            # Call multiplication function and display result
            print("Multiplication Result:", multiplication(a, b))
        # Case 4: Division
        case "4":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            # Call division function
            division(a, b)
        # Case 5: Modulus
        case "5":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            # Call modulus function
            modulus(a, b)
        # Case 6: Power Calculation
        case "6":
            a = float(input("Enter base number: "))
            b = float(input("Enter power: "))
            # Call power function and display result
            print("Power Result:", power(a, b))
        # Case 7: Factorial Calculation
        case "7":
            n = int(input("Enter a number: "))
            # Call factorial function
            factorial(n)
        # Case 8: Exit
        case "8":
            print("Thank you for using the calculator!")
            break
        # Default case: Handle invalid menu selection
        case _:
            print("Invalid choice! Please select a number from 1 to 8.")