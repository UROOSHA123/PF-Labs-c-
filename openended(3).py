# Bank Management System
# Accept initial account balance from the user
balance = float(input("Enter your initial account balance: PKR "))
# Function to check account balance
def check_balance():
    print("Your current account balance is: PKR", balance)
# Function to deposit amount
def deposit():
    global balance
    amount = float(input("Enter amount to deposit: PKR "))
    # Check whether deposit amount is valid
    if amount > 0:
        balance = balance + amount
        print("Amount deposited successfully!")
        print("Updated Balance: PKR", balance)
    else:
        print("Invalid amount! Please enter a positive amount.")
# Function to withdraw amount
def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: PKR "))
    # Check whether withdrawal amount is valid
    if amount > 0:
        # Check whether sufficient balance is available
        if amount <= balance:
            balance = balance - amount
            print("Amount withdrawn successfully!")
            print("Remaining Balance: PKR", balance)
        else:
            print("Insufficient balance!")
    else:
        print("Invalid amount! Please enter a positive amount.")
# Function to calculate profit on savings
def calculate_profit():
    # Accept annual profit rate and time
    rate = float(input("Enter annual profit rate (%): "))
    years = float(input("Enter time period in years: "))
    # Check whether rate and time are valid
    if rate >= 0 and years > 0:
        # Calculate simple profit
        profit = balance * rate * years / 100
        print("Your savings profit is: PKR", profit)
        print("Total Balance with Profit: PKR", balance + profit)
    else:
        print("Invalid profit rate or time period!")
# Main program loop
while True:
    # Display SmartBank menu
    print("\n===== WELCOME TO SMARTBANK =====")
    print("1. Check Account Balance")
    print("2. Deposit Amount")
    print("3. Withdraw Amount")
    print("4. Calculate Profit on Savings")
    print("5. Exit")
    # Get user's menu selection
    try:
        choice = int(input("Enter your choice (1-5): "))
        # Handle menu options using match-case
        match choice:
            case 1:
                check_balance()
            case 2:
                deposit()
            case 3:
                withdraw()
            case 4:
                calculate_profit()
            case 5:
                print("Thank you for banking with SmartBank!")
                break
            case _:
                print("Invalid choice! Please select between 1 and 5.")
    except ValueError:
        print("Invalid input! Please enter a valid number.")