#Personal Expense Tracker
def add_expense():
    try:
        amount = float(input("Enter expense amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        category = input("Enter category (Food/Travel/Shopping etc.): ")
        description = input("Enter description: ")

        with open("expenses.txt", "a") as file:
            file.write(f"{amount}|{category}|{description}\n")

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount!")


def view_expenses():
    try:
        with open("expenses.txt", "r") as file:
            records = file.readlines()

        if len(records) == 0:
            print("No expenses found!")
            return

        print("\n---------- ALL EXPENSES ----------")

        for i, record in enumerate(records, start=1):
            amount, category, description = record.strip().split("|")

            print(f"\nExpense {i}")
            print("Amount:", amount)
            print("Category:", category)
            print("Description:", description)

    except FileNotFoundError:
        print("No expenses found!")


def search_expense():
    try:
        search_category = input("Enter category to search: ").lower()

        with open("expenses.txt", "r") as file:
            records = file.readlines()

        found = False

        for record in records:
            amount, category, description = record.strip().split("|")

            if category.lower() == search_category:
                print("\nExpense Found!")
                print("Amount:", amount)
                print("Category:", category)
                print("Description:", description)
                found = True

        if not found:
            print("No expense found in this category!")

    except FileNotFoundError:
        print("No expenses found!")


def delete_expense():
    try:
        with open("expenses.txt", "r") as file:
            records = file.readlines()

        if len(records) == 0:
            print("No expenses available to delete!")
            return

        view_expenses()

        try:
            expense_no = int(input("\nEnter expense number to delete: "))

            if expense_no < 1 or expense_no > len(records):
                print("Invalid expense number!")
                return

            deleted_record = records.pop(expense_no - 1)

            with open("expenses.txt", "w") as file:
                file.writelines(records)

            print("Expense deleted successfully!")

        except ValueError:
            print("Please enter a valid number!")

    except FileNotFoundError:
        print("No expenses found!")


def calculate_total():
    try:
        with open("expenses.txt", "r") as file:
            records = file.readlines()

        total = 0

        for record in records:
            amount, category, description = record.strip().split("|")
            total += float(amount)

        print("\nTotal Expenses =", total)

    except FileNotFoundError:
        print("No expenses found!")

    except ValueError:
        print("Invalid data found in expense file!")


# MAIN PROGRAM

while True:

    print("\n========== PERSONAL EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expense by Category")
    print("4. Delete Expense")
    print("5. Calculate Total Expenses")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    match choice:

        case "1":
            add_expense()

        case "2":
            view_expenses()

        case "3":
            search_expense()

        case "4":
            delete_expense()

        case "5":
            calculate_total()

        case "6":
            print("Thank you for using Personal Expense Tracker!")
            break

        case _:
            print("Invalid choice! Please try again.")
