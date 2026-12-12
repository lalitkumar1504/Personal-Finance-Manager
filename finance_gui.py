import tkinter as tk
import csv
import os

# CSV File
FILE_NAME = "finance.csv"

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Type", "Amount"])

# Functions
def add_income():
    amount = amount_entry.get()

    if amount == "":
        result_label.configure(text="Enter Income Amount")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Income", amount])

    result_label.configure(text=f"✅ Income ₹{amount} Saved")
    amount_entry.delete(0, "end")


def add_expense():
    amount = amount_entry.get()

    if amount == "":
        result_label.configure(text="Enter Expense Amount")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Expense", amount])

    result_label.configure(text=f"✅ Expense ₹{amount} Saved")
    amount_entry.delete(0, "end")


def view_summary():
    total_income = 0
    total_expense = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            try:
                amount = float(row[1])

                if row[0] == "Income":
                    total_income += amount

                elif row[0] == "Expense":
                    total_expense += amount

            except (ValueError, IndexError):
                continue
            
           

    balance = total_income - total_expense
    result_label.configure(
        text=f"Income: ₹{total_income} | Expense: ₹{total_expense} | Balance: ₹{balance}"
    )


# Main Window
app = tk.Tk()
app.title("Personal Finance Manager")
app.geometry("800x500")

# Title
title = tk.Label(
    app,
    text="💰 Personal Finance Manager",
    font=("Arial", 25)
)
title.pack(pady=20)

# Entry
amount_entry = tk.Entry(app, width=30)
amount_entry.insert(0, "Enter Amount")
amount_entry.pack(pady=20)

# Buttons
income_btn = tk.Button(app, text="Add Income", command=add_income)
income_btn.pack(pady=10)

expense_btn = tk.Button(app, text="Add Expense", command=add_expense)
expense_btn.pack(pady=10)

summary_btn = tk.Button(app, text="View Summary", command=view_summary)
summary_btn.pack(pady=10)

# Result Label
result_label = tk.Label(app, text="")
result_label.pack(pady=30)

app.mainloop()