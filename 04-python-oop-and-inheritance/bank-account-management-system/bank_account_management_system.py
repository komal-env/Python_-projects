
class BankAccount:

    def __init__(self, account_holder, pin, balance):
        self.__account_holder = account_holder
        self.__pin = pin
        self.__balance = balance

    # Getter method
    def get_balance(self, pin):
        if pin == self.__pin:
            return self.__balance
        else:
            print("Incorrect PIN!")
            return None

    # Deposit money
    def deposit(self, amount, pin):
        if pin == self.__pin:
            if amount > 0:
                self.__balance += amount
                print("Money deposited successfully!")
            else:
                print("Enter a valid amount!")
        else:
            print("Incorrect PIN!")

    # Withdraw money
    def withdraw(self, amount, pin):
        if pin == self.__pin:
            if amount <= 0:
                print("Enter a valid amount!")
            elif amount <= self.__balance:
                self.__balance -= amount
                print("Withdrawal successful!")
            else:
                print("Insufficient balance!")
        else:
            print("Incorrect PIN!")

    # Change PIN
    def set_pin(self, old_pin, new_pin):
        if old_pin == self.__pin:
            if len(str(new_pin)) == 4:
                self.__pin = new_pin
                print("PIN changed successfully!")
            else:
                print("PIN must contain 4 digits!")
        else:
            print("Incorrect old PIN!")

    # Display account details
    def display_details(self):
        print("\n========== ACCOUNT DETAILS ==========")
        print("Account Holder:", self.__account_holder)
        print("Balance: Rs.", self.__balance)
        print("=====================================")


# Creating object
account = BankAccount("Komal", 1234, 5000)

while True:

    print("\n=====================================")
    print("       BANK ACCOUNT MANAGEMENT")
    print("=====================================")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Change PIN")
    print("5. Account Details")
    print("6. Exit")
    print("=====================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        pin = int(input("Enter your PIN: "))
        balance = account.get_balance(pin)

        if balance is not None:
            print("Your current balance is: Rs.", balance)

    elif choice == "2":
        pin = int(input("Enter your PIN: "))
        amount = float(input("Enter deposit amount: "))
        account.deposit(amount, pin)

    elif choice == "3":
        pin = int(input("Enter your PIN: "))
        amount = float(input("Enter withdrawal amount: "))
        account.withdraw(amount, pin)

    elif choice == "4":
        old_pin = int(input("Enter old PIN: "))
        new_pin = int(input("Enter new PIN: "))
        account.set_pin(old_pin, new_pin)

    elif choice == "5":
        account.display_details()

    elif choice == "6":
        print("Thank you for using our banking system!")
        break

    else:
        print("Invalid choice! Please try again.")
