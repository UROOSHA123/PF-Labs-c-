# Library Book Issue System
# Store book information
books = {
    101: {"name": "Programming Fundamentals", "available": True},
    102: {"name": "Linear Algebra", "available": True},
    103: {"name": "Functional English", "available": True},
    104: {"name": "Islamic Studies", "available": True}
}
# Function to issue a book
def issue_book():
    book_id = int(input("Enter Book ID: "))
    # Check whether the book ID exists
    if book_id in books:
        if books[book_id]["available"] == True:
            # Check issue eligibility
            eligible = input("Are you eligible to issue a book? (yes/no): ")
            if eligible.lower() == "yes":
                books[book_id]["available"] = False
                print("Book issued successfully!")
                print("Book Name:", books[book_id]["name"])
            else:
                print("You are not eligible to issue a book.")
        else:
            print("Sorry! This book is currently unavailable.")
    else:
        print("Invalid Book ID!")
# Function to return a book
def return_book():
    book_id = int(input("Enter Book ID: "))
    # Check whether the book ID exists
    if book_id in books:
        if books[book_id]["available"] == False:
            books[book_id]["available"] = True
            print("Book returned successfully!")
            print("Book Name:", books[book_id]["name"])
        else:
            print("This book was not issued.")
    else:
        print("Invalid Book ID!")
# Function to check book availability
def check_availability():
    book_id = int(input("Enter Book ID: "))
    # Check book ID and availability
    if book_id in books:
        if books[book_id]["available"] == True:
            print("Book is available.")
        else:
            print("Book is currently issued.")
    else:
        print("Invalid Book ID!")
# Function to calculate late return fine
def calculate_fine():
    days = int(input("Enter number of overdue days: "))
    # Calculate fine at PKR 50 per overdue day
    if days >= 0:
        if days > 0:
            fine = days * 50
            print("Total Fine: PKR", fine)
            payment = input("Have you paid the fine? (yes/no): ")
            if payment.lower() == "yes":
                print("Fine paid successfully!")
            else:
                print("Fine payment is pending.")
        else:
            print("No late fine. Book returned on time.")
    else:
        print("Invalid number of days!")
# Function to display library information
def library_information():
    print("\n--- Library Information ---")
    print("Library Name: University Library")
    print("Total Books:", len(books))
    print("Fine Rate: PKR 50 per overdue day")
    print("\nAvailable Books:")
    for book_id, details in books.items():
        if details["available"] == True:
            print(book_id, "-", details["name"])
# Main program loop
while True:
    # Display menu
    print("\n===== LIBRARY BOOK ISSUE SYSTEM =====")
    print("1. Issue a Book")
    print("2. Return a Book")
    print("3. Check Book Availability")
    print("4. Calculate Late Return Fine")
    print("5. Display Library Information")
    print("6. Exit")
    # Get user's choice
    try:
        choice = int(input("Enter your choice (1-6): "))
        # Match-case to perform selected operation
        match choice:
            case 1:
                issue_book()
            case 2:
                return_book()
            case 3:
                check_availability()
            case 4:
                calculate_fine()
            case 5:
                library_information()
            case 6:
                print("Thank you for using the Library System!")
                break
            case _:
                print("Invalid choice! Please select between 1 and 6.")
    except ValueError:
        print("Invalid input! Please enter a valid number.")