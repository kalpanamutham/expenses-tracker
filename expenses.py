import csv  # To read/write expenses from a CSV file
import os  # To check if the file already exists
from datetime import datetime  # To validate date format

# A list to store all expense records
expenses = []

# Variable to store the monthly budget
budget = None

# File name to store expenses
file_name = "expenses.csv"


# Load expenses from the CSV file when the program starts
def load_expenses():
    if os.path.exists(file_name):
        with open(file_name, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                row['amount'] = float(row['amount'])  # Convert amount to number
                expenses.append(row)
        print("Previous expenses loaded.\n")
    else:
        print("No previous expenses found. Starting fresh.\n")


# Save all expenses to the CSV file
def save_expenses():
    with open(file_name, mode='w', newline='') as file:
        fieldnames = ['date', 'category', 'amount', 'description']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for expense in expenses:
            writer.writerow(expense)
    print("Expenses saved to file.\n")


# Function to add a new expense
def add_expense():
    print("\nAdd a New Expense")
    date = input("Enter the date (YYYY-MM-DD): ")

    # Check if date is in correct format
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.\n")
        return

    category = input("Enter the category (e.g., Food, Travel): ")

    # Get amount and check it's a number
    try:
        amount = float(input("Enter the amount spent: "))
    except ValueError:
        print("Invalid amount. Please enter a number.\n")
        return

    description = input("Enter a brief description: ")

    # Create a dictionary for the expense
    expense = {
        'date': date,
        'category': category,
        'amount': amount,
        'description': description
    }

    # Add the expense to the list
    expenses.append(expense)
    print("Expense added successfully!\n")


# Function to view all stored expenses
def view_expenses():
    print("\nYour Expenses:")
    if not expenses:
        print("No expenses found.\n")
        return

    for index, expense in enumerate(expenses, start=1):
        if all(key in expense for key in ('date', 'category', 'amount', 'description')):
            print(
                f"{index}. {expense['date']} | {expense['category']} | ${expense['amount']:.2f} | {expense['description']}")
        else:
            print(f"{index}. Incomplete data, skipped.")

    print()  # Print a blank line at the end


# Function to set a monthly budget
def set_budget():
    global budget
    try:
        budget = float(input("Enter your monthly budget: "))
        print(f"Monthly budget set to ${budget:.2f}\n")
    except ValueError:
        print("Invalid input. Please enter a number.\n")


# Function to track spending against the budget
def track_budget():
    if budget is None:
        print("Please set a budget first using option 3.\n")
        return

    total_spent = sum(exp['amount'] for exp in expenses)
    print(f"\nTotal spent: ${total_spent:.2f}")

    if total_spent > budget:
        print("⚠️  You have exceeded your budget!\n")
    else:
        remaining = budget - total_spent
        print(f"You have ${remaining:.2f} left for the month.\n")


# Menu to let the user interact with the program
def show_menu():
    while True:
        print("=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Set/Track Budget")
        print("4. Save Expenses")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            set_budget()
            track_budget()
        elif choice == '4':
            save_expenses()
        elif choice == '5':
            save_expenses()
            print("Thank you for using the Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.\n")


# Main program starts here
if __name__ == "__main__":
    load_expenses()  # Load existing data from file
    show_menu()  # Show the menu and start interaction
