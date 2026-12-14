from lib.validation import clean_text

class Category:
    def __init__(self, name, budget_limit):
        self.name = name
        self.budget_limit = budget_limit

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = clean_text(value, "category name")


    @property
    def budget_limit(self):
        return self._budget_limit

    @budget_limit.setter
    def budget_limit(self, value):
        if isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0:
            self._budget_limit = value
        else:
            raise ValueError("The budget set must be a value greater than 0")


    def to_dict(self):
        data = {"name": self.name, "budget_limit": self.budget_limit}
        return data

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["budget_limit"])