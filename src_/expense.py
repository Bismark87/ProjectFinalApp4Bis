


class Expense:
    def __init__(self, date, category, amount, description, expense_id=None):
        self.date = date
        self.category = category
        self.amount = amount
        self.description = description
        self.expense_id = expense_id

    def to_dictionary(self):
        return {
            "date": self.date,
            "category": self.category,
            "amount": self.amount,
            "description": self.description,
        }