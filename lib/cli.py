from lib.storage import load_data, save_data
from lib.models.user import User

FILE_PATH = "data/moneywisely.json"

def ask_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please type a number.")
