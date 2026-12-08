


import mysql.connector
import yaml
import os


def connect_to_database(config):

    folder = os.path.dirname(os.path.dirname(__file__))

    file = open(folder + "/config/database.yaml", "r")

    config = yaml.safe_load(file)

    file.close()

    connection = mysql.connector.connect(
        host=config["host"],
        port=config["port"],
        user=config["user"],
        password=config["password"],
        database=config["name"]
    )

    return connection


def add_expense(connection, expense):

    cursor = connection.cursor()

    cursor.execute(
        "SELECT category_id FROM categories WHERE name = %s",
        (expense.category,)
    )

    result = cursor.fetchone()

    if result is None:

        cursor.execute(
            "INSERT INTO categories (name) VALUES (%s)",
            (expense.category,)
        )

        category_id = cursor.lastrowid

    else:

        category_id = result[0]

    sql = """
    INSERT INTO expenses
    (amount, description, expense_date, category_id)
    VALUES (%s, %s, %s, %s)
    """

    values = (
        expense.amount,
        expense.description,
        expense.date,
        category_id
    )

    cursor.execute(sql, values)

    connection.commit()

    cursor.close()

    print("Expense saved successfully!")


def show_expenses(connection):

    cursor = connection.cursor()

    sql = """
    SELECT expenses.expense_id,
           expenses.amount,
           expenses.description,
           expenses.expense_date,
           categories.name

    FROM expenses

    JOIN categories
    ON expenses.category_id = categories.category_id
    """

    cursor.execute(sql)

    results = cursor.fetchall()

    if len(results) == 0:

        print("No expenses found.")

    else:

        for expense in results:

            print("--------------------")
            print("ID:", expense[0])
            print("Amount:", expense[1])
            print("Description:", expense[2])
            print("Date:", expense[3])
            print("Category:", expense[4])

    cursor.close()


def delete_expense(connection, expense_id):

    cursor = connection.cursor()

    sql = "DELETE FROM expenses WHERE expense_id = %s"

    cursor.execute(sql, (expense_id,))

    connection.commit()

    if cursor.rowcount > 0:

        print("Expense deleted.")

    else:

        print("Expense not found.")

    cursor.close()


def get_total(connection):

    cursor = connection.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")

    result = cursor.fetchone()

    if result[0] is None:

        print("Total: $0")

    else:

        print("Total: $", result[0])

    cursor.close()


def show_categories(connection):

    cursor = connection.cursor()

    cursor.execute("SELECT name FROM categories")

    results = cursor.fetchall()

    for category in results:

        print(category[0])

    cursor.close()