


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