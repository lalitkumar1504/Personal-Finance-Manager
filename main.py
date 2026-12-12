import csv
import os

FILE_NAME = "finance.csv"

# Create file if not exists
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Type", "Amount", "Category"])


while True:

    print("\n===== PERSONAL FINANCE MANAGER =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Summary")
    print("4. Transaction History")
    print("5. Exit")

    choice = input("Enter Choice: ")

    # Add Income
    if choice == "1":

        amount = input("Enter Income Amount: ")

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Income", amount, "Salary"])

        print("✅ Income Added Successfully")

    # Add Expense
    elif choice == "2":

        amount = input("Enter Expense Amount: ")

        category = input(
            "Category (Food/Travel/Shopping/Bills): "
        )

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Expense", amount, category])

        print("✅ Expense Added Successfully")

    # Summary
    elif choice == "3":

        total_income = 0
        total_expense = 0

        with open(FILE_NAME, "r") as file:

            reader = csv.reader(file)

            next(reader)

            for row in reader:

                if row[0] == "Income":
                    total_income += float(row[1])

                elif row[0] == "Expense":
                    total_expense += float(row[1])

        balance = total_income - total_expense

        print("\n===== SUMMARY =====")
        print("Total Income :", total_income)
        print("Total Expense :", total_expense)
        print("Current Balance :", balance)

    # History
    elif choice == "4":

        print("\n===== TRANSACTION HISTORY =====")

        with open(FILE_NAME, "r") as file:

            reader = csv.reader(file)

            next(reader)

            for row in reader:

                print(
                    f"Type: {row[0]} | Amount: ₹{row[1]} | Category: {row[2]}"
                )

    # Exit
    elif choice == "5":

        print("Thank You")
        break

    else:

        print("5 Invalid Choice")