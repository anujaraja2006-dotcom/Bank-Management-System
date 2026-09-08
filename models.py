from dataclasses import dataclass
from datetime import datetime


@dataclass
class Account:
    id: int
    customer_name: str
    balance: float = 0.0


@dataclass
class Transaction:
    transaction_id: int
    account_id: int
    transaction_type: str
    amount: float
    timestamp: datetime
    balance_after: float