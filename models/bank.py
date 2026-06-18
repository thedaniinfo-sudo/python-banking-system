"""
models/bank.py
--------------
Bank class - saare accounts ko manage karta hai.
Dictionary use hoti hai accounts store karne ke liye.
"""

import json
import os
from datetime import datetime
from .account import Account


class Bank:
    """
    Pura bank system manage karta hai.
    Accounts dictionary me store hote hain: {account_number: Account}
    Persistence ke liye JSON file use hoti hai.
    """

    DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "accounts.json")

    def __init__(self, bank_name: str = "PyBank"):
        self.bank_name = bank_name
        self.accounts: dict[str, Account] = {}
        self._counter = 1000  # account number seed
        self._load_data()      # load saved accounts from JSON (if exists)

    # ------------------------------------------------------------------ #
    #  Account Number Generator
    # ------------------------------------------------------------------ #

    def _generate_account_number(self) -> str:
        """Unique account number banata hai jaise PB-10001"""
        self._counter += 1
        return f"PB-{self._counter}"

    # ------------------------------------------------------------------ #
    #  CRUD Operations
    # ------------------------------------------------------------------ #

    def create_account(self, holder_name: str, initial_deposit: float,
                       account_type: str = "savings") -> Account:
        """
        Naya account kholta hai.
        Returns: Account object
        """
        acc_num = self._generate_account_number()
        account = Account(acc_num, holder_name, initial_deposit, account_type)
        self.accounts[acc_num] = account
        self._save_data()
        return account

    def get_account(self, account_number: str) -> Account:
        """
        Account number se account dhundta hai.
        Raises: KeyError if not found
        """
        acc = self.accounts.get(account_number)
        if not acc:
            raise KeyError(f"Account '{account_number}' not found.")
        return acc

    def delete_account(self, account_number: str) -> str:
        """
        Account permanently delete karta hai (pehle close karta hai).
        Returns: confirmation message
        """
        acc = self.get_account(account_number)
        payout = 0.0
        if acc.is_active:
            payout = acc.close_account()
        del self.accounts[account_number]
        self._save_data()
        return (f"Account {account_number} deleted. "
                f"Remaining balance of Rs. {payout:,.2f} returned to holder.")

    # ------------------------------------------------------------------ #
    #  Transactions
    # ------------------------------------------------------------------ #

    def deposit(self, account_number: str, amount: float, note: str = "") -> str:
        acc = self.get_account(account_number)
        msg = acc.deposit(amount, note)
        self._save_data()
        return msg

    def withdraw(self, account_number: str, amount: float, note: str = "") -> str:
        acc = self.get_account(account_number)
        msg = acc.withdraw(amount, note)
        self._save_data()
        return msg

    def transfer(self, from_acc: str, to_acc: str, amount: float) -> str:
        """
        Ek account se doosre me paise transfer karta hai.
        """
        sender   = self.get_account(from_acc)
        receiver = self.get_account(to_acc)

        # withdraw raises error if insufficient
        sender.withdraw(amount, f"Transfer to {to_acc}")
        receiver.deposit(amount, f"Transfer from {from_acc}")
        self._save_data()

        return (f"Rs. {amount:,.2f} transferred from {from_acc} to {to_acc}.\n"
                f"  {sender.holder_name} new balance : Rs. {sender.balance:,.2f}\n"
                f"  {receiver.holder_name} new balance: Rs. {receiver.balance:,.2f}")

    # ------------------------------------------------------------------ #
    #  Queries / Reports
    # ------------------------------------------------------------------ #

    def search_by_name(self, name: str) -> list[Account]:
        """Naam se accounts dhundta hai (partial match, case-insensitive)."""
        name_lower = name.lower()
        return [acc for acc in self.accounts.values()
                if name_lower in acc.holder_name.lower()]

    def list_all_accounts(self) -> list[Account]:
        """Saare accounts ki list."""
        return list(self.accounts.values())

    def get_total_deposits(self) -> float:
        """Bank me total deposits."""
        return sum(acc.balance for acc in self.accounts.values() if acc.is_active)

    def get_bank_summary(self) -> dict:
        """Bank ka summary report."""
        active   = [a for a in self.accounts.values() if a.is_active]
        inactive = [a for a in self.accounts.values() if not a.is_active]
        return {
            "bank_name":        self.bank_name,
            "total_accounts":   len(self.accounts),
            "active_accounts":  len(active),
            "closed_accounts":  len(inactive),
            "total_deposits":   self.get_total_deposits(),
            "report_time":      datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }

    # ------------------------------------------------------------------ #
    #  Persistence  (JSON)
    # ------------------------------------------------------------------ #

    def _save_data(self):
        """Accounts ko JSON file me save karta hai."""
        os.makedirs(os.path.dirname(self.DATA_FILE), exist_ok=True)
        data = {
            "_counter": self._counter,
            "accounts": {}
        }
        for num, acc in self.accounts.items():
            data["accounts"][num] = {
                "account_number": acc.account_number,
                "holder_name":    acc.holder_name,
                "balance":        acc.balance,
                "account_type":   acc.account_type,
                "is_active":      acc.is_active,
                "created_at":     acc.created_at,
                "transactions":   acc.transactions,
            }
        with open(self.DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)

    def _load_data(self):
        """JSON file se accounts load karta hai (app restart ke baad bhi data rehta hai)."""
        if not os.path.exists(self.DATA_FILE):
            return
        try:
            with open(self.DATA_FILE, "r") as f:
                data = json.load(f)
            self._counter = data.get("_counter", 1000)
            for num, acc_data in data.get("accounts", {}).items():
                # Reconstruct Account without __init__ validation
                acc = Account.__new__(Account)
                acc.account_number = acc_data["account_number"]
                acc.holder_name    = acc_data["holder_name"]
                acc.balance        = acc_data["balance"]
                acc.account_type   = acc_data["account_type"]
                acc.is_active      = acc_data["is_active"]
                acc.created_at     = acc_data["created_at"]
                acc.transactions   = acc_data["transactions"]
                self.accounts[num] = acc
        except (json.JSONDecodeError, KeyError):
            print("[Warning] Could not load saved data. Starting fresh.")
