


from ProjectFinalApp4Bis import database


def add_expense(storage_type, storage, connection, expense):

    if storage_type == "file":

        storage.add_expense(expense)

    else:

        database.add_expense(connection, expense)


def show_expenses(storage_type, storage, connection):

    if storage_type == "file":

        storage.show_expenses()

    else:

        database.show_expenses(connection)


def delete_expense(storage_type, storage, connection, number):

    if storage_type == "file":

        storage.delete_expense(number)

    else:

        database.delete_expense(connection, number)


def get_total(storage_type, storage, connection):

    if storage_type == "file":

        storage.get_total()

    else:

        database.get_total(connection)


def show_categories(storage_type, storage, connection):

    if storage_type == "file":

        storage.show_categories()

    else:

        database.show_categories(connection)