from lib.models.transaction import Transaction #parent class
from lib.models.category import Category #used for the one-to-many relationship(one category has many expenses)
from lib.models.label import Label #used for the many_to_many relationship(one expense has many labels and a label can have many expenses)



class Expense(Transaction): #child class to transaction class
    def __init__(self, amount, date, description, category):
        super().__init__(amount, date, description)
        self.category = category
        self._labels = []

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if not isinstance(value, Category):
            raise ValueError("Invaid category, please select a category")
        else:
            self._category = value


    @property
    def labels(self):
        return list(self._labels) #read only, no replacing
    
    def add_label(self, label):
        if not isinstance(label, Label):
            raise ValueError("Please select or add a label")
        elif label in self._labels: #ignores duplicate labels
            return
        else:
            self._labels.append(label)

    def signed_amount(self):
        return -self.amount

    def to_dict(self):
        data = {"type": "expense", "amount" : self.amount, "date": self.date, "description": self.description, "category": self.category.name, "labels": [label.name for label in self.labels]}
        return data

    @classmethod
    def from_dict(cls, data, category, labels_by_name):
       expense = cls(data["amount"], data["date"], data["description"], category)

       for name in data["labels"]:
           if name not in labels_by_name:
               labels_by_name[name] = Label(name)
           expense.add_label(labels_by_name[name])

       return expense
