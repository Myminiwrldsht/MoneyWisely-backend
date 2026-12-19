import json

def save_data(data, path):
    with open(path, "w") as file:
        json.dump(data, file, indent=2)

def load_data(path):
    try:
        with open(path, "r") as file:
             return json.load(file)
    except FileNotFoundError:
        return None