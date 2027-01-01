
class BankAccount:
    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.__balance = balance  # Encapsulation

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully!")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawn successfully!")
        else:
            print("Insufficient balance!")

    def check_balance(self):
        print("Current Balance:", self.__balance)

    def display_details(self):
        print("\nAccount Holder:", self.name)
        print("Account Number:", self.account_number)
        print("Balance:", self.__balance)


# Creating an object
account = BankAccount("Vindhya", 12345, 5000)

while True:
    print("\n--- BANK ACCOUNT MANAGEMENT ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Display Account Details")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        amount = float(input("Enter deposit amount: "))
        account.deposit(amount)

    elif choice == 2:
        amount = float(input("Enter withdrawal amount: "))
        account.withdraw(amount)

    elif choice == 3:
        account.check_balance()

    elif choice == 4:
        account.display_details()

    elif choice == 5:
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid choice!")
