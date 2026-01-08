import tkinter as tk

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("300x300")

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

root.mainloop()
