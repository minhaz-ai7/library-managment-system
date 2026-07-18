import json


def load_books():

    try:
        with open("books.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []


def save_books(books):

    with open("books.json", "w") as file:
        json.dump(books, file, indent=4)