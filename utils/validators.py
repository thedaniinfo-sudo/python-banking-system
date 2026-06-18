"""
utils/validators.py
--------------------
Input validation functions - saari checks yahan hain.
"""


def validate_amount(prompt: str) -> float:
    """
    User se amount input leta hai aur validate karta hai.
    Sirf positive numbers allow hain.
    """
    while True:
        try:
            value = float(input(prompt).strip())
            if value <= 0:
                print("  [!] Amount must be greater than zero. Try again.")
                continue
            return value
        except ValueError:
            print("  [!] Invalid input. Please enter a numeric value.")


def validate_non_empty(prompt: str, field_name: str = "Value") -> str:
    """
    User se non-empty string input leta hai.
    """
    while True:
        value = input(prompt).strip()
        if not value:
            print(f"  [!] {field_name} cannot be empty. Try again.")
            continue
        if len(value) < 2:
            print(f"  [!] {field_name} is too short. Minimum 2 characters.")
            continue
        return value


def validate_account_type() -> str:
    """
    User se account type (savings/current) input leta hai.
    """
    while True:
        choice = input("  Account Type (1 = Savings, 2 = Current): ").strip()
        if choice == "1":
            return "savings"
        elif choice == "2":
            return "current"
        else:
            print("  [!] Invalid choice. Enter 1 or 2.")


def validate_yes_no(prompt: str) -> bool:
    """
    User se yes/no confirmation leta hai.
    Returns True for yes, False for no.
    """
    while True:
        choice = input(prompt + " (y/n): ").strip().lower()
        if choice in ("y", "yes"):
            return True
        elif choice in ("n", "no"):
            return False
        else:
            print("  [!] Please enter 'y' or 'n'.")


def validate_menu_choice(prompt: str, valid_range: range) -> int:
    """
    Menu choice validate karta hai.
    valid_range: range object jaise range(1, 8)
    """
    while True:
        try:
            choice = int(input(prompt).strip())
            if choice in valid_range:
                return choice
            print(f"  [!] Please enter a number between {valid_range.start} and {valid_range.stop - 1}.")
        except ValueError:
            print("  [!] Invalid input. Please enter a number.")
