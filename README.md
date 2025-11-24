# chandu_cha_
This is based on the money expenditure
import datetime
 class WeeklyExpenseTracker:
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
    def week_summary(self, year, week_number):
        total_income = 0
        total_expense = 0
        category_expense = {}
        for t in self.transactions:
            tx_year, tx_week, _ = t['date'].isocalendar()
            if tx_year == year and tx_week == week_number:
                if t['type'] == 'income':
                    total_income += t['amount']
                else:
                    total_expense += t['amount']
                    category_expense[t['category']] = category_expense.get(t['category'], 0) + t['amount']
        print(f"Summary for Year {year}, Week {week_number}:")
        print(f"Total Income: ${total_income}")
        print("Expenses by Category:")
        for cat, amt in category_expense.items():
            print(f"  {cat}: ${amt}")
        print(f"Total Expenses: ${total_expense}")
        print(f"Net Savings: ${total_income - total_expense}")
 # Example Usage
 tracker = WeeklyExpenseTracker()
 tracker.add_transaction(1200, 'Salary', 'income', datetime.date(2025, 11, 17))
 tracker.add_transaction(300, 'Groceries', 'expense', datetime.date(2025, 11, 18))
 tracker.add_transaction(100, 'Transport', 'expense', datetime.date(2025, 11, 20))
 tracker.add_transaction(50, 'Entertainment', 'expense', datetime.date(2025, 11, 21))
 # For week 47 of 2025 (which covers Nov 17 to Nov 23)
 tracker.week_summary(2025, 47)
 Summary for Year 2025, Week 47:
 Total Income: $1200
 Expenses by Category:
  Groceries: $300
  Transport: $100
