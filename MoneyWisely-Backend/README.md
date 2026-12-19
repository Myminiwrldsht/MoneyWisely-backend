# MoneyWisely Python Application

## What it does:

- It is a terminal application that helps a student see where money goes and helps them stay within budget.

## Features:

- The user can create a profile or pick an existing one
- The user can add spending categories with a budget
- The user can record income and expenses
- The user can add labels to an expense
- The user can view all transactions
- The user see their balance
- The user can update an expense amount
- Data is saved to a JSON file and loaded again next time


## Setup:
1. Clone the repository:

   ```bash
   git clone git@github.com:Myminiwrldsht/MoneyWisely-backend.git
   cd MoneyWisely-backend
   ```

2. Install the dependencies and start the environment:

   ```bash
   pipenv install
   pipenv shell
   ```
## How to run:

```bash
python main.py
```
Choose a number from the menu and follows the prompts.

## Project structure:

```text
├── main.py              # starts the app
├── lib/
│   ├── cli.py           # menus and user input
│   ├── tracker.py       # calculations (balance)
│   ├── storage.py       # saves and loads the JSON file
│   ├── validation.py    # shared input checks
│   └── models/
│       ├── transaction.py   # parent class
│       ├── income.py        # child of Transaction
│       ├── expense.py       # child of Transaction
│       ├── category.py
│       ├── label.py
│       └── user.py
└── data/                # saved JSON files (not uploaded to GitHub)
```

## Class Relationships:
1. **Inheritance:** `Income` and `expense` both inherit from `Transaction`
2. **One-to-many:** one **Category** has many expenses.
2. **One-to-many:** one `User` has many transactions and many categories.
3. **Many-to-many:** one `Expense` can have many `Labels` and one `Label` can be on many expenses.
4. **Encapsulation:** attributes are private (like `_amount`) and are changed only through setters that validate the data.

## How data is saved
- Each object has a `to_dict` method that turns itinto a dictionary and `storage.py` writes it to a JSON file. Relationships are saved by name. When the app starts, `from_dict` rebuilds the objects.

## Future improvements

1. Many different users would be saved using emails and passwords. Authentication would be used for each sign-in.

2. Adding a general semester budget.

3. The user would be able to delete records and filter them by labels.

## Author

Lakeisha Maya.