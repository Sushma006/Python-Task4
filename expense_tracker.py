import csv
import os
from datetime import datetime

CSV_FILE = "expenses.csv"
HEADERS = ["id", "date", "description", "amount", "category"]


def ensure_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(HEADERS)


def add_expense(description, amount, category):
    try:
        amount = float(amount)
    except ValueError:
        print("Amount must be a number.")
        return

    row = [
        str(int(datetime.now().timestamp() * 1000)),
        datetime.now().strftime("%Y-%m-%d"),
        description.strip(),
        f"{amount:.2f}",
        category.strip().title()
    ]

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(row)

    print("Expense added successfully!")


def view_all():
    ensure_csv()

    with open(CSV_FILE, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))

    if len(rows) <= 1:
        print("No expenses found.")
        return

    total = 0

    print("\n========== EXPENSES ==========")

    for row in rows[1:]:
        print(f"{row[0]} | {row[1]} | {row[2]} | ₹{row[3]} | {row[4]}")
        total += float(row[3])

    print("------------------------------")
    print(f"Total spent: ₹{total:.2f}")


def search_category(category):
    ensure_csv()

    with open(CSV_FILE, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))[1:]

    results = [row for row in rows if row[4].lower() == category.lower()]

    if not results:
        print("No records found for category:", category)
        return

    print("\n===== CATEGORY RESULTS =====")

    for row in results:
        print(f"{row[0]} | {row[1]} | {row[2]} | ₹{row[3]} | {row[4]}")


def monthly_total(month):
    ensure_csv()

    with open(CSV_FILE, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))[1:]

    filtered = [row for row in rows if row[1].startswith(month)]

    if not filtered:
        print("No records for month:", month)
        return

    total = sum(float(row[3]) for row in filtered)

    print(f"Monthly total for {month}: ₹{total:.2f}")


def run():
    ensure_csv()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All")
        print("3. Search by Category")
        print("4. Monthly Total")
        print("5. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            description = input("Description: ")
            amount = input("Amount: ")
            category = input("Category: ")
            add_expense(description, amount, category)

        elif choice == "2":
            view_all()

        elif choice == "3":
            category = input("Category: ")
            search_category(category)

        elif choice == "4":
            month = input("Month (YYYY-MM): ")
            monthly_total(month)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    run()