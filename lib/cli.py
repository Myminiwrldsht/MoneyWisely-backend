from lib.storage import load_data, save_data
from lib.models.user import User
from lib.models.category import Category
from lib.models.income import Income
from lib.models.expense import Expense
from lib.models.label import Label
from lib.tracker import calculate_balance, expenses_in_category


FILE_PATH = "data/moneywisely.json"

def ask_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please type a number.")


def add_category(user):
    name = input("Category name: ")
    budget = ask_number("Budget (Ksh): ")
    try: 
        category = Category(name, budget)
        user.add_category(category)
        save_data(user.to_dict(), FILE_PATH)
        print("Category added successfully")
    except ValueError as error:
        print(error)


def add_income(user):
    amount = ask_number("Enter income amount: ")
    date = input("Enter a valid date in the format (YYYY-MM-DD): ")
    description = input("Enter a description: ")
    source = input("Enter a source name (e.g Part-time job): ")
    try:
        income = Income(amount, date, description, source)
        user.add_transaction(income)
        save_data(user.to_dict(), FILE_PATH)
        print("Income added successfully")
    except ValueError as error:
        print(error)


def add_expense(user):
    if len(user.categories) == 0:
        print("Add a category name first.")
        return
    
    for category in user.categories:
        print(category.name)

    chosen = None
    name = input("Enter a category name: ")

    for category in user.categories:
        if category.name.lower() == name.strip().lower():
           chosen = category
           break
    if chosen is None:
        print("Category not found")
        return

    amount = ask_number("Enter expense amount: ")
    date = input("Enter a valid date in the format (YYYY-MM-DD): ")
    description = input("Enter a description: ")

    try:
        expense = Expense(amount, date, description, chosen)
        label_text = input("Add a label (press Enter to skip): ").strip() #optional add label prompt
        if label_text:
            expense.add_label(Label(label_text))
        user.add_transaction(expense)
        save_data(user.to_dict(), FILE_PATH)
        print("Expense added successfully")

    except ValueError as error:
        print(error)


def view_transactions(user): #viewing all transactions from the user
    if len(user.transactions) == 0:
        print("No transactions yet")
        return
    number = 1
    for transaction in user.transactions:
        print(number, transaction.date, transaction.description, transaction.signed_amount())
        number += 1


def show_balance(user):
    print(f"Balance: Ksh {calculate_balance(user):,.2f}")


def view_budgets(user):
    if len(user.categories) == 0:
        print("No categories yet")
        return
    
    for category in user.categories:
        expenses = expenses_in_category(user, category.name)
        total_spent = sum(expense.amount for expense in expenses)
        print(f"{category.name}: Ksh {total_spent:,.2f} spent / Ksh {category.budget_limit:,.2f}")


def update_expense(user):
    if len(user.transactions) == 0:
        print("No transactions yet")
        return

    view_transactions(user)
    number = int(ask_number("Which number do you want to update?"))
    index = number - 1

    if index < 0 or index >= len(user.transactions):
        print("Invalid number")
        return

    transaction = user.transactions[index]

    if not isinstance(transaction, Expense):
        print("Only expenses can be updated")
        return

    new_amount = ask_number("New amount: ")
    try:
        transaction.amount = new_amount 
        save_data(user.to_dict(), FILE_PATH)
        print("Expense updated successfully")
    except ValueError as error:
        print(error)


def run_menu(user):
    while True:
        show_menu()
        choice = input("Choose an option: ")
        if choice == "1":
            add_category(user)
        elif choice == "2":
            add_income(user)
        elif choice == "3":
            add_expense(user)
        elif choice == "4":
            view_transactions(user)
        elif choice == "5":
            update_expense(user)
        elif choice == "6":
            show_balance(user)
        elif choice == "7":
            view_budgets(user)
        elif choice == "8":
            print("Goodbye! Thank you for using MoneyWisely")
            break
        else:
            print("Please choose a number from 1 to 8")



def show_menu():
    print("==== MoneyWisely ====")
    print("1. Add category")
    print("2. Add income")
    print("3. Add expense")
    print("4. View transactions")
    print("5. Update an expense")
    print("6. Show balance")
    print("7. View budgets")
    print("8. Exit")


def start():
    data = load_data(FILE_PATH)
    if data is None:
        while True:
            name = input("What is your name?")
            try:
                user = User(name)
                break
            except ValueError as error:
                print(error)
        save_data(user.to_dict(), FILE_PATH)
    else:
        user = User.from_dict(data) #rebuilding the user object from data
        print("Welcome, " + user.name + "!")
    run_menu(user)