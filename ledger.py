from models import Account, Transaction
from collections import defaultdict

from exceptions import (
    AccountNotFoundError,
    InsufficientFundsError
)


class BankLedger:

    def __init__(self):
        self.accounts = {}
        self.customer_index = defaultdict(list)

    # Create a new account
    def create_account(self, customer_name):

        account_id = max(self.accounts.keys(), default=0) + 1

        account = Account(
            id=account_id,
            customer_name=customer_name,
            balance=0.0
        )

        
        self.accounts[account_id] = account

        # Week 2: Update customer index
        self.customer_index[customer_name].append(account_id)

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
        # Week 2: Log transaction
        account.transactions.append(
            Transaction(
                type="Deposit",
                amount=amount
            )
        )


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

        # Week 2: Log transaction
        account.transactions.append(
            Transaction(
                type="Withdraw",
                amount=amount
            )
        )

        return account.balance
    
# --------------------------------
# Transfer Money - Week 2
# --------------------------------

def transfer(self, from_id, to_id, amount):

    if amount <= 0:
        raise ValueError(
            "Transfer amount must be greater than zero."
        )

    # Check both accounts BEFORE changing balance
    source = self.get_account(from_id)
    target = self.get_account(to_id)

    if amount > source.balance:
        raise InsufficientFundsError(
            "Insufficient funds for transfer."
        )

    try:

        # First half: deduct from source
        source.balance -= amount

        # Second half: add to target
        target.balance += amount

        # Log transfer only after success
        source.transactions.append(
            Transaction(
                type="Transfer Sent",
                amount=amount,
                other_account=to_id
            )
        )

        target.transactions.append(
            Transaction(
                type="Transfer Received",
                amount=amount,
                other_account=from_id
            )
        )

        return True

    except Exception:

        # Manual rollback
        source.balance += amount
        raise
# --------------------------------
# Reverse Last Transaction - Week 2
# --------------------------------

def reverse_last_transaction(self, account_id):

    account = self.get_account(account_id)

    if not account.transactions:
        raise ValueError(
            "No transaction available to reverse."
        )

    last_transaction = account.transactions[-1]

    # Reverse Deposit
    if last_transaction.type == "Deposit":

        if account.balance < last_transaction.amount:
            raise ValueError(
                "Cannot reverse deposit."
            )

        account.balance -= last_transaction.amount

    # Reverse Withdraw
    elif last_transaction.type == "Withdraw":

        account.balance += last_transaction.amount

    # Reverse Transfer Sent
    elif last_transaction.type == "Transfer Sent":

        other_account = self.get_account(
            last_transaction.other_account
        )

        if other_account.balance < last_transaction.amount:
            raise ValueError(
                "Cannot reverse transfer. "
                "Receiver has insufficient balance."
            )

        account.balance += last_transaction.amount
        other_account.balance -= last_transaction.amount

        # Remove matching received transaction
        if other_account.transactions:
            other_account.transactions.pop()

    # Reverse Transfer Received
    elif last_transaction.type == "Transfer Received":

        other_account = self.get_account(
            last_transaction.other_account
        )

        if account.balance < last_transaction.amount:
            raise ValueError(
                "Cannot reverse transfer."
            )

        account.balance -= last_transaction.amount
        other_account.balance += last_transaction.amount

        # Remove matching sent transaction
        if other_account.transactions:
            other_account.transactions.pop()

    # Remove reversed transaction
    account.transactions.pop()

    return True
        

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