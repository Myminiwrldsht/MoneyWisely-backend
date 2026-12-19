from lib.validation import clean_text

class Label:
    def __init__(self, name):
        self.name = name


    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = clean_text(value, "label name")

    def to_dict(self):
        data = {"name": self.name}
        return data

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"])