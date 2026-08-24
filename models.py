from dataclasses import dataclass, field


# --------------------------------
# Transaction Model - WEEK 2
# --------------------------------

@dataclass
class Transaction:
    type: str
    amount: float
    other_account: int = None


# --------------------------------
# Account Model
# --------------------------------

@dataclass
class Account:
    id: int
    customer_name: str
    balance: float

    # NEW: Transaction history
    transactions: list = field(
        default_factory=list
    )