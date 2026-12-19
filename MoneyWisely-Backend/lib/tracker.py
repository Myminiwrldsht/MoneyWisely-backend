from lib.models.expense import Expense

def calculate_balance(user):
    total = 0
    for transaction in user.transactions:
        total += transaction.signed_amount()
    return total

def expenses_in_category(user, category_name):
    found = []
    for transaction in user.transactions:
        if isinstance(transaction, Expense) and transaction.category.name == category_name:
            found.append(transaction)
    return found
