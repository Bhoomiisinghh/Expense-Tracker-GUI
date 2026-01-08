import tkinter as tk

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("300x200")

label = tk.Label(root, text="Expense Tracker App")
label.pack(pady=20)

root.mainloop()
