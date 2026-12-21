
class BankAccount:

    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, name, account_no, balance):
        self.name = name
        self._account_no = account_no
        self.__balance = balance
        self.history = []

        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited " + str(amount))
            print("Amount deposited successfully")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn " + str(amount))
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount

            self.history.append("Transferred " + str(amount))
            other.history.append("Received " + str(amount))

            print("Transfer successful")
        else:
            print("Transfer failed")

    def display(self):
        print("\nName:", self.name)
        print("Account Number:", self._account_no)
        print("Balance:", self.__balance)
        print("Transaction History:", self.history)

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_account(number):
        return number.isdigit() and len(number) == 10


accounts = {}

while True:

    print("\n--- BANK MANAGEMENT SYSTEM ---")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Display Account")
    print("6. Update Interest Rate")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        number = input("Enter 10 digit account number: ")

        if BankAccount.validate_account(number) and number not in accounts:
            balance = float(input("Enter opening balance: "))

            accounts[number] = BankAccount(name, number, balance)
            print("Account created successfully")
        else:
            print("Invalid or duplicate account number")

    elif choice in ["2", "3", "5"]:
        number = input("Enter account number: ")

        if number not in accounts:
            print("Account not found")
            continue

        account = accounts[number]

        if choice == "2":
            amount = float(input("Enter deposit amount: "))
            account.deposit(amount)

        elif choice == "3":
            amount = float(input("Enter withdrawal amount: "))
            account.withdraw(amount)

        else:
            account.display()

    elif choice == "4":
        sender = input("Enter sender account number: ")
        receiver = input("Enter receiver account number: ")

        if sender in accounts and receiver in accounts:
            amount = float(input("Enter transfer amount: "))
            accounts[sender].transfer(accounts[receiver], amount)
        else:
            print("Account not found")

    elif choice == "6":
        rate = float(input("Enter new interest rate: "))
        BankAccount.update_interest(rate)
        print("Interest rate updated:", BankAccount.interest_rate)

    elif choice == "0":
        print("Thank you for banking!")
        break

    else:
        print("Invalid choice")

print("Total Accounts:", BankAccount.total_accounts)
