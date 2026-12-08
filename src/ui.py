


from expense_tracker.expense import Expense

from expense_tracker import expense_service


def add_new_expense(storage_type, storage, connection):

    print("\nADD NEW EXPENSE")

    amount = input("Enter amount: ")

    description = input("Enter description: ")

    date = input("Enter date (YYYY-MM-DD): ")

    category = input("Enter category: ")

    expense = Expense(
        amount,
        description,
        date,
        category
    )

    expense_service.add_expense(
        storage_type,
        storage,
        connection,
        expense
    )


def show_options():

    print("\n======================")
    print("    EXPENSE TRACKER")
    print("======================")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. View Total")
    print("5. View Categories")
    print("6. Exit")


def run_menu(storage_type, storage, connection):

    while True:

        show_options()

        answer = input("\nChoose an option: ")

        if answer == "1":

            add_new_expense(
                storage_type,
                storage,
                connection
            )

        elif answer == "2":

            expense_service.show_expenses(
                storage_type,
                storage,
                connection
            )

        elif answer == "3":

            number = int(input("Enter expense ID/number: "))

            expense_service.delete_expense(
                storage_type,
                storage,
                connection,
                number
            )

        elif answer == "4":

            expense_service.get_total(
                storage_type,
                storage,
                connection
            )

        elif answer == "5":

            expense_service.show_categories(
                storage_type,
                storage,
                connection
            )

        elif answer == "6":

            print("Goodbye!")

            break

        else:

            print("Please enter a number from 1 to 6.")