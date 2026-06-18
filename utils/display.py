"""
utils/display.py
-----------------
Console display helper functions - saari pretty-print aur formatting yahan hai.
"""

import os


# ------------------------------------------------------------------ #
#  Screen helpers
# ------------------------------------------------------------------ #

def clear_screen():
    """Terminal clear karta hai (Windows aur Linux dono pe kaam karta hai)."""
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    """User ko agle screen tak rukne deta hai."""
    input("\n  Press Enter to continue...")


def print_separator(char: str = "-", width: int = 50):
    print("  " + char * width)


def print_header(title: str, width: int = 50):
    print("\n  " + "=" * width)
    print(f"  {'PyBank':^{width}}")
    print(f"  {title:^{width}}")
    print("  " + "=" * width)


# ------------------------------------------------------------------ #
#  Menus
# ------------------------------------------------------------------ #

def show_main_menu():
    print_header("MAIN MENU")
    print()
    print("  [1]  Open New Account")
    print("  [2]  Deposit Money")
    print("  [3]  Withdraw Money")
    print("  [4]  Transfer Funds")
    print("  [5]  Check Balance")
    print("  [6]  Account Statement")
    print("  [7]  Search Account")
    print("  [8]  View All Accounts")
    print("  [9]  Bank Summary Report")
    print("  [10] Close / Delete Account")
    print("  [0]  Exit")
    print()
    print_separator()


def show_statement_menu():
    print_header("STATEMENT OPTIONS")
    print()
    print("  [1]  Mini Statement (last 5 transactions)")
    print("  [2]  Full Statement (all transactions)")
    print("  [0]  Back")
    print()
    print_separator()


# ------------------------------------------------------------------ #
#  Account display
# ------------------------------------------------------------------ #

def display_account(account):
    """Single account ki detail print karta hai."""
    print(account)  # uses Account.__str__


def display_accounts_table(accounts: list):
    """Accounts ko table format me print karta hai."""
    if not accounts:
        print("\n  No accounts found.")
        return

    print()
    print_separator("=")
    header = f"  {'No.':<5} {'Account #':<12} {'Holder Name':<22} {'Type':<10} {'Balance':>12} {'Status':<8}"
    print(header)
    print_separator("-")

    for i, acc in enumerate(accounts, 1):
        status = "Active" if acc.is_active else "Closed"
        row = (
            f"  {i:<5} "
            f"{acc.account_number:<12} "
            f"{acc.holder_name:<22} "
            f"{acc.account_type.capitalize():<10} "
            f"Rs. {acc.balance:>9,.2f} "
            f"{status:<8}"
        )
        print(row)

    print_separator("=")
    print(f"  Total accounts listed: {len(accounts)}")


def display_transactions(transactions: list, title: str = "Transaction History"):
    """Transaction list ko table me print karta hai."""
    if not transactions:
        print("\n  No transactions found.")
        return

    print_header(title)
    print()
    print_separator("-")
    print(f"  {'#':<4} {'Type':<14} {'Amount':>12} {'Balance':>12}  {'Note':<22}  {'Time'}")
    print_separator("-")

    for i, txn in enumerate(transactions, 1):
        print(
            f"  {i:<4} "
            f"{txn['type']:<14} "
            f"Rs. {txn['amount']:>9,.2f} "
            f"Rs. {txn['balance']:>9,.2f}  "
            f"{txn['note']:<22}  "
            f"{txn['timestamp']}"
        )

    print_separator("-")


def display_bank_summary(summary: dict):
    """Bank summary report print karta hai."""
    print_header("BANK SUMMARY REPORT")
    print()
    print(f"  Bank Name        : {summary['bank_name']}")
    print(f"  Total Accounts   : {summary['total_accounts']}")
    print(f"  Active Accounts  : {summary['active_accounts']}")
    print(f"  Closed Accounts  : {summary['closed_accounts']}")
    print(f"  Total Deposits   : Rs. {summary['total_deposits']:,.2f}")
    print(f"  Report Generated : {summary['report_time']}")
    print_separator()


# ------------------------------------------------------------------ #
#  Messages
# ------------------------------------------------------------------ #

def success(msg: str):
    print(f"\n  [✔]  {msg}")


def error(msg: str):
    print(f"\n  [✘]  {msg}")


def info(msg: str):
    print(f"\n  [i]  {msg}")


def warning(msg: str):
    print(f"\n  [!]  {msg}")
