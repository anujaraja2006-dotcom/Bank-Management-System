class AccountNotFoundError(Exception):
    """Raised when an account does not exist."""
    pass


class InsufficientFundsError(Exception):
    """Raised when withdrawal amount exceeds balance."""
    pass