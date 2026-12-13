from lib.models.transaction import Transaction

class Expense(Transaction):
    def __init__(self, amount, date, description, category):
        super().__init__(amount, date, description)
        self.category = category

    def signed_amount(self):
        return -self.amount