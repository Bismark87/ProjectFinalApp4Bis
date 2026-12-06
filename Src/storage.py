


import json

from src.expense import Expense


def save_to_file(expenses, filename):

    data = []

    for expense in expenses:
        data.append(expense.to_dictionary())

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

    print("Expenses saved successfully.")


def load_from_file(filename):

    expenses = []

    with open(filename, "r") as file:
        data = json.load(file)

    for item in data:

        expense = Expense(
            item["date"],
            item["category"],
            item["amount"],
            item["description"]
        )

        expenses.append(expense)

    return expenses