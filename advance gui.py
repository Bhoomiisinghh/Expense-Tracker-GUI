import tkinter as tk
import sqlite3

# ---------- FUNCTIONS ----------
def save_expense():
    amount = amount_entry.get()
    category = category_entry.get()

    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO expenses (amount, category) VALUES (?, ?)",
        (amount, category)
    )

    conn.commit()
    conn.close()

    status_label.config(text="Expense Saved ✅")

def view_expenses():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    output_text.delete(1.0, tk.END)

    for row in rows:
        output_text.insert(
            tk.END,
            f"ID: {row[0]} | Amount: {row[1]} | Category: {row[2]}\n"
        )

    conn.close()

# ---------- GUI ----------
# ---------- GUI ----------
# ---------- GUI ----------
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x450")
root.configure(bg="#f5f7fa")

title = tk.Label(
    root,
    text="Expense Tracker",
    font=("Arial", 18, "bold"),
    bg="#f5f7fa",
    fg="#333"
)
title.pack(pady=10)

tk.Label(root, text="Amount", bg="#f5f7fa", font=("Arial", 11)).pack()
amount_entry = tk.Entry(root, font=("Arial", 11), width=25)
amount_entry.pack(pady=5)

tk.Label(root, text="Category", bg="#f5f7fa", font=("Arial", 11)).pack()
category_entry = tk.Entry(root, font=("Arial", 11), width=25)
category_entry.pack(pady=5)

tk.Button(
    root,
    text="Add Expense",
    command=save_expense,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11),
    width=20
).pack(pady=8)

tk.Button(
    root,
    text="View Expenses",
    command=view_expenses,
    bg="#2196F3",
    fg="white",
    font=("Arial", 11),
    width=20
).pack(pady=5)

status_label = tk.Label(
    root,
    text="",
    bg="#f5f7fa",
    fg="green",
    font=("Arial", 10, "bold")
)
status_label.pack(pady=5)

output_text = tk.Text(
    root,
    height=10,
    width=45,
    font=("Consolas", 10)
)
output_text.pack(pady=10)

root.mainloop()




