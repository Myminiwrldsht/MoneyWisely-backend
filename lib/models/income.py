from lib.models.transaction import Transaction

class Income(Transaction):
    def __init__(self, amount, date, description, source):
        super().__init__(amount, date, description)
        self.source = source
        # self.amount = amount

    @property
    def source(self):
        return self._source

    @source.setter
    def source(self, value):
        if isinstance(value, str) and value.strip():
            self._source = value.strip()
        else:
             raise ValueError("The source must not be empty")

    def signed_amount(self):
        return self.amount