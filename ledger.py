from models import Account
from exceptions import (
    AccountNotFoundError,
    InsufficientFundsError
)


class BankLedger:

    def __init__(self):
        self.accounts = {}

    # Create a new account
    def create_account(self, customer_name):

        account_id = max(self.accounts.keys(), default=0) + 1

        account = Account(
            id=account_id,
            customer_name=customer_name,
            balance=0.0
        )

        self.accounts[account_id] = account

        return account

    # Find an account
    def get_account(self, account_id):

        if account_id not in self.accounts:
            raise AccountNotFoundError(
                f"Account {account_id} not found."
            )

        return self.accounts[account_id]

    # Deposit money
    def deposit(self, account_id, amount):

        if amount <= 0:
            raise ValueError(
                "Deposit amount must be greater than zero."
            )

        account = self.get_account(account_id)

        account.balance += amount

        return account.balance

    # Withdraw money
    def withdraw(self, account_id, amount):

        if amount <= 0:
            raise ValueError(
                "Withdrawal amount must be greater than zero."
            )

        account = self.get_account(account_id)

        if amount > account.balance:
            raise InsufficientFundsError(
                "Insufficient funds."
            )

        account.balance -= amount

        return account.balance

    # Check balance
    def check_balance(self, account_id):

        account = self.get_account(account_id)

        return account.balance

    # Close account
    def close_account(self, account_id):

        account = self.get_account(account_id)

        if account.balance != 0:
            raise ValueError(
                "Account cannot be closed while balance is not zero."
            )

        del self.accounts[account_id]