from lib.validation import clean_text
from lib.models.transaction import Transaction

class User:
    def __init__(self, name):
        self.name = name
        self._transactions = []

    @property
    def transactions(self):
        return list(self._transactions) #read only, no replacing

    def add_transaction(self, transaction):
        if not isinstance(transaction, Transaction):
            raise ValueError("Please add an expense or income")
        else:
            self._transactions.append(transaction)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = clean_text(value, "user name")