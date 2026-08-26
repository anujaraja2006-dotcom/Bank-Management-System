from ledger import BankLedger
from exceptions import (
    AccountNotFoundError,
    InsufficientFundsError
)


class BankCLI:

    def __init__(self, ledger):
        self.ledger = ledger

    # --------------------------------
    # Read Account ID
    # --------------------------------

    def read_account_id(self):

        while True:

            try:
                account_id = int(
                    input("Enter account ID: ")
                )

                if account_id <= 0:
                    print("Account ID must be positive.")
                    continue

                return account_id

            except ValueError:
                print("Please enter a valid account ID.")

    # --------------------------------
    # Read Amount
    # --------------------------------

    def read_amount(self):

        while True:

            try:
                amount = float(
                    input("Enter amount: ")
                )

                if amount <= 0:
                    print("Amount must be greater than zero.")
                    continue

                return amount

            except ValueError:
                print("Please enter a valid amount.")

    # --------------------------------
    # Create Account
    # --------------------------------

    def create_account(self):

        customer_name = input(
            "Enter customer name: "
        ).strip()

        if not customer_name:
            print("Customer name cannot be empty.")
            return

        account = self.ledger.create_account(
            customer_name
        )

        print("\nAccount created successfully!")
        print("Account ID :", account.id)
        print("Customer   :", account.customer_name)
        print("Balance    :", account.balance)

    # --------------------------------
    # Deposit
    # --------------------------------

    def deposit(self):

        account_id = self.read_account_id()
        amount = self.read_amount()

        balance = self.ledger.deposit(
            account_id,
            amount
        )

        print("\nDeposit successful!")
        print("New balance:", balance)

    # --------------------------------
    # Withdraw
    # --------------------------------

    def withdraw(self):

        account_id = self.read_account_id()
        amount = self.read_amount()

        balance = self.ledger.withdraw(
            account_id,
            amount
        )

        print("\nWithdrawal successful!")
        print("New balance:", balance)

    # --------------------------------
    # Balance Inquiry
    # --------------------------------

    def check_balance(self):

        account_id = self.read_account_id()

        account = self.ledger.get_account(
            account_id
        )

        print("\nAccount Details")
        print("--------------------------")
        print("Account ID :", account.id)
        print("Customer   :", account.customer_name)
        print("Balance    :", account.balance)

    # --------------------------------
    # Transfer
    # --------------------------------

    def transfer(self):

        from_id = self.read_account_id()

        to_id = self.read_account_id()

        amount = self.read_amount()

        self.ledger.transfer(
            from_id,
            to_id,
            amount
        )

        print("\nTransfer successful!")

    # --------------------------------
    # Reverse Last Transaction
    # --------------------------------

    def reverse_transaction(self):

        account_id = self.read_account_id()

        balance = self.ledger.reverse_last_transaction(
            account_id
        )

        print("\nLast transaction reversed successfully!")

        print("New balance:", balance)

    def find_customer_accounts(self):

        customer_name = input("Enter customer name:").strip()
        accounts = self.ledger.find_customer_accounts(
            customer_name
        )

        if not accounts:

            print("\nNo accounts found.")
            return
        print(f"\nAccounts belonging to {customer_name}:")

        for account_id in accounts:
            print("Account ID:",account_id)    

    def show_transactions(self):

        account_id = self.read_account_id()

        transactions = self.ledger.get_transactions(
            account_id
        )

        if not transactions:

            print("\nNo transactions found.")
            return

        print("\nTransaction History")
        print("----------------------------")

        for transaction in transactions:

            print("Type:",transaction.type)

            print("Amount:",transaction.amount)

            print("Other Account:",transaction.other_account)

            print("----------------------------")        


    # --------------------------------
    # Close Account
    # --------------------------------

    def close_account(self):

        account_id = self.read_account_id()

        self.ledger.close_account(account_id)

        print("\nAccount closed successfully!")

    # --------------------------------
    # Main Menu
    # --------------------------------

    def run(self):

        while True:

            print("\n==============================")
            print("    BANK MANAGEMENT SYSTEM")
            print("==============================")
            print("1. Create Account")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Check Balance")
            print("5. Close Account")
            print("6. Exit")
            print("==============================")

            choice = input(
                "Enter your choice: "
            ).strip()

            try:

                if choice == "1":
                    self.create_account()

                elif choice == "2":
                    self.deposit()

                elif choice == "3":
                    self.withdraw()

                elif choice == "4":
                    self.check_balance()

                elif choice == "5":
                    self.close_account()

                elif choice == "6":
                    print(
                        "\nThank you for using "
                        "Bank Management System!"
                    )
                    break

                else:
                    print(
                        "Invalid choice. Please select 1-6."
                    )

            except AccountNotFoundError as error:
                print(f"Error: {error}")

            except InsufficientFundsError as error:
                print(f"Error: {error}")

            except ValueError as error:
                print(f"Error: {error}")

            except Exception as error:
                print(f"Unexpected error: {error}")