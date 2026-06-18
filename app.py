"""
app.py
------
Main application controller.
Yahan saare menu handlers hain jo Bank aur display ko connect karte hain.
"""

from models.bank import Bank
from utils import (
    clear_screen, pause, print_header,
    show_main_menu, show_statement_menu,
    display_account, display_accounts_table,
    display_transactions, display_bank_summary,
    validate_amount, validate_non_empty, validate_account_type,
    validate_yes_no, validate_menu_choice,
    success, error, info, warning,
)


class BankingApp:
    """
    Banking application ka main controller.
    Bank object ke saath interact karta hai aur user ko console UI deta hai.
    """

    def __init__(self):
        self.bank = Bank(bank_name="PyBank")

    # ------------------------------------------------------------------ #
    #  Main Loop
    # ------------------------------------------------------------------ #

    def run(self):
        """Application start karta hai aur main loop chalata hai."""
        clear_screen()
        self._splash_screen()
        pause()

        while True:
            clear_screen()
            show_main_menu()
            choice = self._get_main_choice()

            if choice == 0:
                self._exit()
                break
            else:
                clear_screen()
                self._dispatch(choice)
                pause()

    def _get_main_choice(self) -> int:
        while True:
            try:
                ch = int(input("  Enter choice: ").strip())
                if 0 <= ch <= 10:
                    return ch
                print("  [!] Enter a number between 0 and 10.")
            except ValueError:
                print("  [!] Invalid input. Enter a number.")

    def _dispatch(self, choice: int):
        """Choice ke mutabiq handler call karta hai."""
        handlers = {
            1:  self.open_account,
            2:  self.deposit,
            3:  self.withdraw,
            4:  self.transfer,
            5:  self.check_balance,
            6:  self.account_statement,
            7:  self.search_account,
            8:  self.view_all_accounts,
            9:  self.bank_summary,
            10: self.close_account,
        }
        handlers[choice]()

    # ------------------------------------------------------------------ #
    #  Feature 1 : Open New Account
    # ------------------------------------------------------------------ #

    def open_account(self):
        print_header("OPEN NEW ACCOUNT")
        print()
        name         = validate_non_empty("  Enter holder name       : ", "Name")
        acc_type     = validate_account_type()
        min_bal      = 500 if acc_type == "savings" else 1000
        info(f"Minimum initial deposit for {acc_type} account: Rs. {min_bal:,}")
        initial_dep  = validate_amount("  Enter initial deposit    : Rs. ")

        try:
            account = self.bank.create_account(name, initial_dep, acc_type)
            success(f"Account created successfully!")
            display_account(account)
        except ValueError as e:
            error(str(e))

    # ------------------------------------------------------------------ #
    #  Feature 2 : Deposit
    # ------------------------------------------------------------------ #

    def deposit(self):
        print_header("DEPOSIT MONEY")
        print()
        acc_num = validate_non_empty("  Enter account number : ", "Account number")
        amount  = validate_amount("  Enter deposit amount : Rs. ")
        note    = input("  Note (optional)       : ").strip()

        try:
            msg = self.bank.deposit(acc_num, amount, note)
            success(msg)
        except (KeyError, ValueError, PermissionError) as e:
            error(str(e))

    # ------------------------------------------------------------------ #
    #  Feature 3 : Withdraw
    # ------------------------------------------------------------------ #

    def withdraw(self):
        print_header("WITHDRAW MONEY")
        print()
        acc_num = validate_non_empty("  Enter account number  : ", "Account number")
        amount  = validate_amount("  Enter withdrawal amount: Rs. ")
        note    = input("  Note (optional)        : ").strip()

        try:
            msg = self.bank.withdraw(acc_num, amount, note)
            success(msg)
        except (KeyError, ValueError, PermissionError) as e:
            error(str(e))

    # ------------------------------------------------------------------ #
    #  Feature 4 : Transfer
    # ------------------------------------------------------------------ #

    def transfer(self):
        print_header("TRANSFER FUNDS")
        print()
        from_acc = validate_non_empty("  From account number : ", "Account number")
        to_acc   = validate_non_empty("  To account number   : ", "Account number")

        if from_acc == to_acc:
            error("Cannot transfer to the same account.")
            return

        amount = validate_amount("  Transfer amount      : Rs. ")

        # Show preview
        try:
            sender   = self.bank.get_account(from_acc)
            receiver = self.bank.get_account(to_acc)
        except KeyError as e:
            error(str(e))
            return

        print(f"\n  From : {sender.holder_name} ({from_acc})")
        print(f"  To   : {receiver.holder_name} ({to_acc})")
        print(f"  Amt  : Rs. {amount:,.2f}")

        if not validate_yes_no("\n  Confirm transfer?"):
            info("Transfer cancelled.")
            return

        try:
            msg = self.bank.transfer(from_acc, to_acc, amount)
            success(msg)
        except (KeyError, ValueError, PermissionError) as e:
            error(str(e))

    # ------------------------------------------------------------------ #
    #  Feature 5 : Check Balance
    # ------------------------------------------------------------------ #

    def check_balance(self):
        print_header("CHECK BALANCE")
        print()
        acc_num = validate_non_empty("  Enter account number : ", "Account number")

        try:
            acc = self.bank.get_account(acc_num)
            display_account(acc)
        except KeyError as e:
            error(str(e))

    # ------------------------------------------------------------------ #
    #  Feature 6 : Account Statement
    # ------------------------------------------------------------------ #

    def account_statement(self):
        clear_screen()
        show_statement_menu()
        choice = validate_menu_choice("  Enter choice: ", range(0, 3))

        if choice == 0:
            return

        acc_num = validate_non_empty("\n  Enter account number : ", "Account number")

        try:
            acc = self.bank.get_account(acc_num)
            if choice == 1:
                txns = acc.get_mini_statement(5)
                display_transactions(txns, f"Mini Statement – {acc.holder_name}")
            else:
                txns = acc.get_full_statement()
                display_transactions(txns, f"Full Statement – {acc.holder_name}")
        except KeyError as e:
            error(str(e))

    # ------------------------------------------------------------------ #
    #  Feature 7 : Search Account
    # ------------------------------------------------------------------ #

    def search_account(self):
        print_header("SEARCH ACCOUNT")
        print()
        print("  [1]  Search by Account Number")
        print("  [2]  Search by Name")
        print()
        choice = validate_menu_choice("  Enter choice: ", range(1, 3))

        if choice == 1:
            acc_num = validate_non_empty("  Enter account number : ", "Account number")
            try:
                acc = self.bank.get_account(acc_num)
                display_account(acc)
            except KeyError as e:
                error(str(e))
        else:
            name = validate_non_empty("  Enter name to search : ", "Name")
            results = self.bank.search_by_name(name)
            if results:
                info(f"Found {len(results)} account(s):")
                display_accounts_table(results)
            else:
                warning(f"No accounts found matching '{name}'.")

    # ------------------------------------------------------------------ #
    #  Feature 8 : View All Accounts
    # ------------------------------------------------------------------ #

    def view_all_accounts(self):
        print_header("ALL ACCOUNTS")
        all_accounts = self.bank.list_all_accounts()
        if not all_accounts:
            warning("No accounts exist in the system yet.")
            return
        display_accounts_table(all_accounts)

    # ------------------------------------------------------------------ #
    #  Feature 9 : Bank Summary
    # ------------------------------------------------------------------ #

    def bank_summary(self):
        summary = self.bank.get_bank_summary()
        display_bank_summary(summary)

    # ------------------------------------------------------------------ #
    #  Feature 10 : Close / Delete Account
    # ------------------------------------------------------------------ #

    def close_account(self):
        print_header("CLOSE ACCOUNT")
        print()
        acc_num = validate_non_empty("  Enter account number : ", "Account number")

        try:
            acc = self.bank.get_account(acc_num)
            display_account(acc)

            if not acc.is_active:
                warning("This account is already closed.")
                if validate_yes_no("  Permanently delete from system?"):
                    msg = self.bank.delete_account(acc_num)
                    success(msg)
                return

            warning("This will permanently close the account.")
            if not validate_yes_no("  Are you sure?"):
                info("Operation cancelled.")
                return

            msg = self.bank.delete_account(acc_num)
            success(msg)

        except KeyError as e:
            error(str(e))

    # ------------------------------------------------------------------ #
    #  Splash & Exit
    # ------------------------------------------------------------------ #

    def _splash_screen(self):
        print("""
  ╔══════════════════════════════════════════════════╗
  ║                                                  ║
  ║        ██████╗ ██╗   ██╗██████╗  █████╗         ║
  ║        ██╔══██╗╚██╗ ██╔╝██╔══██╗██╔══██╗        ║
  ║        ██████╔╝ ╚████╔╝ ██████╔╝███████║        ║
  ║        ██╔═══╝   ╚██╔╝  ██╔══██╗██╔══██║        ║
  ║        ██║        ██║   ██████╔╝██║  ██║        ║
  ║        ╚═╝        ╚═╝   ╚═════╝ ╚═╝  ╚═╝        ║
  ║                                                  ║
  ║         Console-Based Banking System             ║
  ║         Python OOP Coursework Project            ║
  ║                                                  ║
  ╚══════════════════════════════════════════════════╝
        """)

    def _exit(self):
        clear_screen()
        print("""
  ╔══════════════════════════════════════════════╗
  ║                                              ║
  ║   Thank you for using PyBank!                ║
  ║   Data saved. See you next time.             ║
  ║                                              ║
  ╚══════════════════════════════════════════════╝
        """)
