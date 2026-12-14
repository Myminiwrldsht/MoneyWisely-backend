class Category:
    def __init__(self, name, budget_limit):
        self.name = name
        self.budget_limit = budget_limit

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if isinstance(value, str) and value.strip():
            self._name = value.strip()
        else:
            raise ValueError("You must select or input a category name")


    @property
    def budget_limit(self):
        return self._budget_limit

    @budget_limit.setter
    def budget_limit(self, value):
        if isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0:
            self._budget_limit = value
        else:
            raise ValueError("The budget set must be a value greater than 0")