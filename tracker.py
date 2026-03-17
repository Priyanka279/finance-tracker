import csv
import os
from datetime import date

FILE = "expenses.csv"
HEADERS = ["date", "category", "description", "amount"]

def load_expenses():
    """Load expenses from CSV. Returns a list of dicts."""
    if not os.path.exists(FILE):
        return []
    
    expenses = []
    with open(FILE, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)
    return expenses

def save_expenses(expenses):
    """Save the full list of expenses to CSV."""
    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(expenses)
    print("Saved successfully.")

def add_expense(expenses):
    """Prompt user for details and add a new expense."""
    print("\n--- Add New Expense ---")
    
    category = input("Category (Food/Transport/Rent/Other): ").strip().capitalize()
    description = input("Description: ").strip()
    
    while True:
        try:
            amount = float(input("Amount ($): "))
            if amount <= 0:
                print("Amount must be positive.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")
    
    today = str(date.today())
    
    expense = {
        "date": today,
        "category": category,
        "description": description,
        "amount": amount
    }
    
    expenses.append(expense)
    print(f"Added: ${amount:.2f} for {category}")
    return expenses

def view_expenses(expenses):
    """Display all expenses in a readable table."""
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    print("\n--- Your Expenses ---")
    print(f"{'Date':<12} {'Category':<12} {'Description':<25} {'Amount':>8}")
    print("-" * 60)
    
    for e in expenses:
        print(f"{e['date']:<12} {e['category']:<12} {e['description']:<25} ${e['amount']:>7.2f}")
    
    print("-" * 60)
    total = sum(e["amount"] for e in expenses)
    print(f"{'Total':<50} ${total:>7.2f}")

def show_summary(expenses):
    """Show spending totals by category."""
    if not expenses:
        print("No data to summarize.")
        return
    
    totals = {}
    for e in expenses:
        cat = e["category"]
        totals[cat] = totals.get(cat, 0) + e["amount"]
    
    print("\n--- Spending Summary ---")
    for cat, total in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        print(f"  {cat:<15} ${total:.2f}")
    
    top_category = max(totals, key=totals.get)
    grand_total = sum(totals.values())
    
    print(f"\nTotal spent:    ${grand_total:.2f}")
    print(f"Biggest spend:  {top_category} (${totals[top_category]:.2f})")

def main():
    expenses = load_expenses()
    
    while True:
        print("\n===== Finance Tracker =====")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Show summary")
        print("4. Save & quit")
        
        choice = input("\nChoose (1-4): ").strip()
        
        if choice == "1":
            expenses = add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            save_expenses(expenses)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()