from lib.models.transaction import Transaction
from lib.models.category import Category


class Expense(Transaction): #child class to transaction class
    def __init__(self, amount, date, description, category):
        super().__init__(amount, date, description)
        self.category = category

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if not isinstance(value, Category):
            raise ValueError("Invaid category, please select a category")
        else:
            self._category = value

    def signed_amount(self):
        return -self.amount