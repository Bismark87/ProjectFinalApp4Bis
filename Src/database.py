


import yaml
import mysql.connector

from pathlib import Path
from src.expense import Expense


def get_connection():

    config_path = (
        Path(__file__).parent.parent
        / "config"
        / "database.yaml"
    )

    with open(config_path, "r") as file:
        settings = yaml.safe_load(file)

    connection = mysql.connector.connect(
        host=settings["host"],
        port=settings["port"],
        user=settings["user"],
        password=settings["password"],
        database=settings["database"]
    )

    return connection


class ExpenseDatabase:

    def save_expenses(self, expenses):

        connection = get_connection()
        cursor = connection.cursor()

        try:

            for expense in expenses:

                cursor.execute(
                    """
                    INSERT INTO categories (name)
                    VALUES (%s)
                    ON DUPLICATE KEY UPDATE
                    category_id = LAST_INSERT_ID(category_id)
                    """,
                    (expense.category,)
                )

                category_id = cursor.lastrowid

                if expense.expense_id is None:

                    cursor.execute(
                        """
                        INSERT INTO expenses
                        (expense_date, amount, description, category_id)
                        VALUES (%s, %s, %s, %s)
                        """,
                        (
                            expense.date,
                            expense.amount,
                            expense.description,
                            category_id
                        )
                    )

                    expense.expense_id = cursor.lastrowid

                else:

                    cursor.execute(
                        """
                        UPDATE expenses
                        SET expense_date = %s,
                            amount = %s,
                            description = %s,
                            category_id = %s
                        WHERE expense_id = %s
                        """,
                        (
                            expense.date,
                            expense.amount,
                            expense.description,
                            category_id,
                            expense.expense_id
                        )
                    )

            connection.commit()

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

    def load_expenses(self):

        connection = get_connection()
        cursor = connection.cursor()

        try:

            cursor.execute(
                """
                SELECT expenses.expense_id,
                       expenses.expense_date,
                       categories.name,
                       expenses.amount,
                       expenses.description

                FROM expenses

                JOIN categories
                ON expenses.category_id = categories.category_id

                ORDER BY expenses.expense_date
                """
            )

            rows = cursor.fetchall()

            expenses = []

            for row in rows:

                expense = Expense(
                    str(row[1]),
                    row[2],
                    row[3],
                    row[4],
                    row[0]
                )

                expenses.append(expense)

            return expenses

        finally:
            cursor.close()
            connection.close()