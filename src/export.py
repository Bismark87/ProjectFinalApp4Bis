


import csv


def export_to_csv(expenses, filename):

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Date",
            "Category",
            "Amount",
            "Description"
        ])

        for expense in expenses:

            writer.writerow([
                expense.date,
                expense.category,
                expense.amount,
                expense.description
            ])

    print("CSV file created successfully.")