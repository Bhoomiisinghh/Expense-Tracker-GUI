from database import connect_db, create_tables

create_tables()
from datetime import date

USER_ID = 1  # single user for now
def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food, Travel, etc): ")
    description = input("Enter description: ")
    payment_mode = input("Payment mode (Cash/UPI/Card): ")
    today = date.today().isoformat()

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses (user_id, amount, category, description, date, payment_mode)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (USER_ID, amount, category, description, today, payment_mode))

    conn.commit()
    conn.close()

    print("✅ Expense added successfully")

def view_expenses():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT amount, category, description, date, payment_mode
        FROM expenses
    """)

    rows = cursor.fetchall()
    conn.close()

    print("\n📋 All Expenses:")
    for row in rows:
        print(row)
while True:
    print("\n====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        print("Goodbye 👋")
        break
    else:
        print("Invalid choice, try again")

