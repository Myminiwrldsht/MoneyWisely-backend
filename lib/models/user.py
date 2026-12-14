from lib.validation import clean_text
from lib.models.transaction import Transaction
from lib.models.category import Category


class User:
    def __init__(self, name):
        self.name = name
        self._transactions = []
        self._categories = []

    @property
    def transactions(self):
        return list(self._transactions) #read only, no replacing

    def add_transaction(self, transaction):
        if not isinstance(transaction, Transaction):
            raise ValueError("Please add an expense or income")
        else:
            self._transactions.append(transaction)


    @property
    def categories(self):
        return list(self._categories)

    def add_category(self, category):
            if not isinstance(category, Category):
                raise ValueError("Invalid Category, please select a category")
            else:
                self._categories.append(category)

    def to_dict(self):
            data = {"name": self.name, "categories": [category.to_dict() for category in self.categories], "transactions": [transaction.to_dict() for transaction in self.transactions]}
            return data



    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = clean_text(value, "user name")


    