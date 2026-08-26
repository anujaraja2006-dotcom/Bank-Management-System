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
            raise ValueError("No transaction available to reverse.")

        transaction = account.transactions[-1]

        # Reverse Deposit
        if transaction.type == "Deposit":

            if account.balance < transaction.amount:
                raise ValueError("Cannot reverse deposit.")
            account.balance -= transaction.amount

        # Reverse Withdraw
        elif transaction.type == "Withdraw":

            account.balance += transaction.amount

        # Reverse Transfer Sent
        elif transaction.type == "Transfer Sent":

            target = self.get_account(
                transaction.other_account
            )

            if target.balance < transaction.amount:
                raise ValueError("Cannot reverse transfer.")

            account.balance += transaction.amount
            target.balance -= transaction.amount

            # Remove matching receiver transaction
            if target.transactions:
                target.transactions.pop()

        # Reverse Transfer Received
        elif transaction.type == "Transfer Received":
            source = self.get_account(transaction.other_account)

            if account.balance < transaction.amount:
                raise ValueError("Cannot reverse transfer.")

            account.balance -= transaction.amount
            source.balance += transaction.amount

            # Remove matching sender transaction
            if source.transactions:
                source.transactions.pop()

        else:
            raise ValueError("Unknown transaction type.")

        # Remove the transaction that was reversed
        account.transactions.pop()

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
    
    # Find customer
    def find_customer_accounts(self, customer_name):

        return self.customer_index.get(
            customer_name,
            []
        )

    # Get transactions 
    def get_transactions(self, account_id):

        account = self.get_account(account_id)

        return account.transactions  
     