from datetime import datetime
from lib.validation import clean_text


class Transaction: #Parent class to income and expense classes
    def __init__(self, amount, date, description):
        self.amount = amount
        self.date = date
        self.description = description

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
            if  isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0:
                self._amount = value
            else:
                raise ValueError("The amount must be a value greater than 0")


    @property
    def date(self):
        return self._date

    @date.setter
    def date(self, value):
                try:
                    datetime.strptime(value, "%Y-%m-%d")
                    self._date = value
                     
                except(ValueError, TypeError):
                      raise ValueError("The date has an invalid format. Please use the format YYYY-MM-DD")


    @property
    def description(self):
         return self._description

    @description.setter
    def description(self, value):
        self._description = clean_text(value, "description")

