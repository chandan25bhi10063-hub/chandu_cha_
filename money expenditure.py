import datetime
 import matplotlib.pyplot as plt
 class MonthlyExpenseTracker:
    def __init__(self):
        self.transactions = []
    def add_transaction(self, amount, category, trans_type, date=None):
        if trans_type not in ['income', 'expense']:
            raise ValueError("Transaction type must be 'income' or 'expense'")
        if date is None:
            date = datetime.date.today()
        self.transactions.append({
            'amount': amount,
            'category': category,
            'type': trans_type,
            'date': date
        })
    def plot_monthly_expenses(self, year, month):
        category_expenses = {}
        for t in self.transactions:
            if t['type'] == 'expense' and t['date'].year == year and t['date'].month == month:
                category_expenses[t['category']] = category_expenses.get(t['category'], 0) + t['amount']
        if not category_expenses:
            print("No expenses recorded for this month.")
            return
        # Pie chart
        plt.figure(figsize=(6,6))
        plt.pie(category_expenses.values(), labels=category_expenses.keys(), autopct='%1.1f%%', startangle=90, shadow=True)
        plt.title(f"Expense Distribution - {year}-{month:02d}")
        plt.show()
        # Bar chart
        plt.figure(figsize=(8,5))
        plt.bar(category_expenses.keys(), category_expenses.values(), color='skyblue', edgecolor='black')
        plt.title(f"Expenses by Category - {year}-{month:02d}")
        plt.xlabel("Category")
        plt.ylabel("Amount Spent")
        plt.show()
 # Example Usage
 tracker = MonthlyExpenseTracker()
 tracker.add_transaction(1200, 'Rent', 'expense', datetime.date(2025, 11, 2))
 tracker.add_transaction(350, 'Groceries', 'expense', datetime.date(2025, 11, 10))
 tracker.add_transaction(200, 'Transport', 'expense', datetime.date(2025, 11, 15))
 tracker.add_transaction(400, 'Utilities', 'expense', datetime.date(2025, 11, 18))
 tracker.add_transaction(180, 'Entertainment', 'expense', datetime.date(2025, 11, 21))
 tracker.plot_monthly_expenses(2025, 11)