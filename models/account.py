"""
models/account.py
-----------------
Account class - har ek bank account ka blueprint yahan hai.
"""

from datetime import datetime


class Account:
    """
    Ek bank account represent karta hai.
    Attributes: account_number, holder_name, balance, account_type, transactions list.
    """

    ACCOUNT_TYPES = ["savings", "current"]
    MINIMUM_BALANCE = {"savings": 500, "current": 1000}

    def __init__(self, account_number: str, holder_name: str,
                 initial_deposit: float, account_type: str = "savings"):
        """
        Naya account banata hai.
        account_number  : unique ID (auto ya manual)
        holder_name     : account holder ka naam
        initial_deposit : opening balance
        account_type    : 'savings' ya 'current'
        """
        if account_type.lower() not in self.ACCOUNT_TYPES:
            raise ValueError(f"Invalid account type. Choose from: {self.ACCOUNT_TYPES}")

        min_bal = self.MINIMUM_BALANCE[account_type.lower()]
        if initial_deposit < min_bal:
            raise ValueError(
                f"Initial deposit must be at least Rs. {min_bal} for {account_type} account."
            )

        self.account_number = account_number
        self.holder_name = holder_name.strip().title()
        self.balance = initial_deposit
        self.account_type = account_type.lower()
        self.is_active = True
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions = []  # list of dicts

        # Opening transaction record
        self._record_transaction("DEPOSIT", initial_deposit,
                                 "Initial deposit / Account opening")

    # ------------------------------------------------------------------ #
    #  Internal helpers
    # ------------------------------------------------------------------ #

    def _record_transaction(self, txn_type: str, amount: float, note: str = ""):
        """Har transaction ko log karta hai."""
        entry = {
            "type":      txn_type,
            "amount":    amount,
            "balance":   self.balance,
            "note":      note,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        self.transactions.append(entry)

    # ------------------------------------------------------------------ #
    #  Public methods
    # ------------------------------------------------------------------ #

    def deposit(self, amount: float, note: str = "") -> str:
        """
        Paise jama karna.
        Returns: success message
        Raises:  ValueError for invalid amount
        """
        if not self.is_active:
            raise PermissionError("Account is closed. Transactions not allowed.")
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")

        self.balance += amount
        self._record_transaction("DEPOSIT", amount, note or "Cash deposit")
        return f"Rs. {amount:,.2f} deposited successfully. New balance: Rs. {self.balance:,.2f}"

    def withdraw(self, amount: float, note: str = "") -> str:
        """
        Paise nikalna.
        Returns: success message
        Raises:  ValueError / PermissionError
        """
        if not self.is_active:
            raise PermissionError("Account is closed. Transactions not allowed.")
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")

        min_bal = self.MINIMUM_BALANCE[self.account_type]
        if self.balance - amount < min_bal:
            raise ValueError(
                f"Insufficient funds. Minimum balance of Rs. {min_bal} must be maintained.\n"
                f"  Current balance : Rs. {self.balance:,.2f}\n"
                f"  Max withdrawable: Rs. {self.balance - min_bal:,.2f}"
            )

        self.balance -= amount
        self._record_transaction("WITHDRAWAL", amount, note or "Cash withdrawal")
        return f"Rs. {amount:,.2f} withdrawn successfully. New balance: Rs. {self.balance:,.2f}"

    def get_balance(self) -> float:
        """Current balance return karta hai."""
        return self.balance

    def get_mini_statement(self, last_n: int = 5) -> list:
        """Last N transactions return karta hai (default 5)."""
        return self.transactions[-last_n:]

    def get_full_statement(self) -> list:
        """Sari transactions return karta hai."""
        return self.transactions

    def close_account(self) -> float:
        """
        Account band karta hai.
        Returns: remaining balance (for payout)
        """
        if not self.is_active:
            raise PermissionError("Account is already closed.")
        remaining = self.balance
        self.balance = 0.0
        self.is_active = False
        self._record_transaction("ACCOUNT_CLOSED", remaining, "Account closed by user")
        return remaining

    # ------------------------------------------------------------------ #
    #  String representation
    # ------------------------------------------------------------------ #

    def __str__(self) -> str:
        status = "Active" if self.is_active else "Closed"
        return (
            f"\n{'='*45}\n"
            f"  Account Number : {self.account_number}\n"
            f"  Holder Name    : {self.holder_name}\n"
            f"  Account Type   : {self.account_type.capitalize()}\n"
            f"  Balance        : Rs. {self.balance:,.2f}\n"
            f"  Status         : {status}\n"
            f"  Opened On      : {self.created_at}\n"
            f"{'='*45}"
        )

    def __repr__(self) -> str:
        return f"Account(number={self.account_number}, holder={self.holder_name}, balance={self.balance})"
