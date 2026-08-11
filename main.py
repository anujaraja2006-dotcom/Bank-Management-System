from ledger import BankLedger
from cli import BankCLI


def main():

    # Create bank ledger
    ledger = BankLedger()

    # Create console application
    application = BankCLI(ledger)

    # Start application
    application.run()


if __name__ == "__main__":
    main()