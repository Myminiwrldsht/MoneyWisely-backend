from lib.models.transaction import Transaction
from lib.validation import clean_text


class Income(Transaction): #child class to transaction class
    def __init__(self, amount, date, description, source):
        super().__init__(amount, date, description)
        self.source = source
        # self.amount = amount

    @property
    def source(self):
        return self._source

    @source.setter
    def source(self, value):
        self._source = clean_text(value, "source")

    def signed_amount(self):
        return self.amount

    def to_dict(self):
        data = {"type": "income", "amount" : self.amount, "date" : self.date, "description": self.description, "source": self.source}
        return data

    @classmethod
    def from_dict(cls, data):
        return cls(data["amount"], data["date"], data["description"], data["source"])