from lib.validation import clean_text
from lib.models.transaction import Transaction
from lib.models.category import Category
from lib.models.expense import Expense
from lib.models.income import Income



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
            
            for existing in self._categories:
                if existing.name.strip().lower() == category.name.strip().lower(): #checking for duplicate values
                     raise ValueError(f"Category '{category.name}' already exists") 
                
            self._categories.append(category)

    def to_dict(self):
            data = {"name": self.name, "categories": [category.to_dict() for category in self.categories], "transactions": [transaction.to_dict() for transaction in self.transactions]}
            return data

    @classmethod
    def from_dict(cls, data):
         user = cls(data["name"])
         categories_by_name = {}
         labels_by_name = {}

         for item in data["categories"]:
              category = Category.from_dict(item)
              user.add_category(category)
              categories_by_name[category.name] = category
         

         for item in data["transactions"]:
              if item["type"] == "expense":
                   category = categories_by_name[item["category"]]
                   transaction = Expense.from_dict(item, category, labels_by_name)
              else:
                   transaction = Income.from_dict(item)
              user.add_transaction(transaction)
         return user
             
            
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = clean_text(value, "user name")


    