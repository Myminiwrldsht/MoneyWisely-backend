import json

def save_data(data, path):
    with open(path, "w") as file:
        json.dump(data, file, indent=2)