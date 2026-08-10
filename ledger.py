from .models import Account
from .exceptions import (
    AccountNotFoundError,
    InsufficientFundsError
)


class BankLedger:

    def __init__(self):
        self.accounts: dict[int, Account] = {}

    def create_account(self, customer_name: str) -> Account:
        account_id = max(self.accounts.keys(), default=0) + 1

        account = Account(
            id=account_id,
            customer_name=customer_name
        )

        self.accounts[account_id] = account

        return account

    def get_account(self, account_id: int) -> Account:
        if account_id not in self.accounts:
            raise AccountNotFoundError(
                f"Account {account_id} not found."
            )

        return self.accounts[account_id]

    def deposit(self, account_id: int, amount: float):
        if amount <= 0:
            raise ValueError(
                "Deposit amount must be greater than zero."
            )

        account = self.get_account(account_id)
        account.balance += amount

        return account.balance

    def withdraw(self, account_id: int, amount: float):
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

    def check_balance(self, account_id: int):
        account = self.get_account(account_id)

        return account.balance

    def close_account(self, account_id: int):

        account = self.get_account(account_id)

        if account.balance != 0:
            raise ValueError(
                "Account cannot be closed while balance is not zero."
            )

        del self.accounts[account_id]