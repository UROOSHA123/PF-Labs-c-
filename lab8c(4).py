# Define a function without parameters
def printsquare():
    # Create an empty list to store square values
    squares = []
    # Repeat the loop seven times
    for i in range(7):
        # Take an integer input from the user
        num = int(input("Enter an integer: "))
        # Calculate the square of the number
        square = num ** 2
        # Store the square value in the list
        squares.append(square)
    # Display all square values
    print("Square values:", squares)
# Call the function
printsquare()