


from .database import ExpenseDatabase
from .expense import Expense
from .storage import load_from_file, save_to_file
from .export import export_to_csv


def get_expense():
    date = input("Date (YYYY-MM-DD): ")
    category = input("Category: ")
    amount_text = input("Amount: ")
    description = input("Description: ")

    try:
        amount = float(amount_text)
    except ValueError:
        raise ValueError("Amount must be a number.")

    return Expense(date, category, amount, description)


def add_expense(expenses, expense):
    expenses.append(expense)


def print_expenses(expenses):
    if not expenses:
        print("No expenses.")
        return

    for expense in expenses:
        print(
            f"{expense.date} | {expense.category} | "
            f"${expense.amount:.2f} | {expense.description}"
        )


def filter_expenses(expenses, start_date="", end_date="", category=""):
    results = expenses
    if start_date:
        results = [expense for expense in results if expense.date >= start_date]
    if end_date:
        results = [expense for expense in results if expense.date <= end_date]
    if category:
        results = [
            expense
            for expense in results
            if expense.category.lower() == category.lower()
        ]
    return results


def run_menu():
    expenses = []

    database = ExpenseDatabase()

    while True:

        print("\n===== EXPENSE TRACKER =====")

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter Expenses")
        print("4. Save Expenses")
        print("5. Open Expenses")
        print("6. Export to CSV")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":

            expense = get_expense()

            add_expense(expenses, expense)

            print("Expense added.")

        elif choice == "2":

            print_expenses(expenses)

        elif choice == "3":

            start_date = input("Start date or Enter to skip: ")

            end_date = input("End date or Enter to skip: ")

            category = input("Category or Enter to skip: ")

            results = filter_expenses(
                expenses,
                start_date,
                end_date,
                category
            )

            print_expenses(results)

        elif choice == "4":

            print("\n1. Save to JSON file")
            print("2. Save to MySQL database")
            print("3. Save to both")

            save_choice = input("Choose storage option: ")

            try:

                if save_choice == "1":

                    filename = input("Enter filename: ")

                    if not filename:
                        filename = "expenses.json"

                    save_to_file(expenses, filename)

                elif save_choice == "2":

                    database.save_expenses(expenses)

                    print("Saved to database.")

                elif save_choice == "3":

                    filename = input("Enter filename: ")

                    if not filename:
                        filename = "expenses.json"

                    save_to_file(expenses, filename)

                    database.save_expenses(expenses)

                    print("Saved to both locations.")

                else:

                    print("Invalid choice.")

            except Exception as error:

                print("Error saving expenses:", error)

        elif choice == "5":

            print("\n1. Open JSON file")
            print("2. Load from database")

            open_choice = input("Choose option: ")

            try:

                if open_choice == "1":

                    filename = input("Enter filename: ")

                    if not filename:
                        filename = "expenses.json"

                    expenses = load_from_file(filename)

                    print("Expenses loaded from file.")

                elif open_choice == "2":

                    expenses = database.load_expenses()

                    print("Expenses loaded from database.")

                else:

                    print("Invalid choice.")

            except Exception as error:

                print("Error opening expenses:", error)

        elif choice == "6":

            filename = input("Enter CSV filename: ")

            if not filename:
                filename = "expenses.csv"

            export_to_csv(expenses, filename)

        elif choice == "7":

            print("Goodbye!")

            break

        else:

            print("Invalid choice. Try again.")