from bank.ledger import BankLedger

ledger = BankLedger()

account1 = ledger.create_account("Anu")
account2 = ledger.create_account("Rahul")
account3 = ledger.create_account("Priya")

ledger.deposit(account1.id, 3000)
ledger.withdraw(account1.id, 2000)

print("Account:", account1.id)
print("Customer:", account1.customer_name)
print("Balance:", ledger.check_balance(account1.id))