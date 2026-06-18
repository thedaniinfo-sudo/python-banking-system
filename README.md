# PyBank – Console-Based Banking System
### Python OOP Coursework Project

---

## Project Overview

PyBank ek **console-based banking application** hai jo Python ki OOP concepts ko demonstrate karta hai.  
Yeh system multiple accounts ko dictionary mein store karta hai, transactions validate karta hai, aur ek clean console UI provide karta hai.

---

## Features

| Feature | Description |
|---|---|
| Open Account | Savings ya Current account kholna |
| Deposit | Paise jama karna |
| Withdraw | Paise nikalna (minimum balance check ke saath) |
| Transfer | Ek account se doosre mein funds transfer |
| Check Balance | Account balance dekhna |
| Mini Statement | Last 5 transactions |
| Full Statement | Saari transactions |
| Search | Naam ya account number se dhundna |
| View All | Saare accounts ki table |
| Bank Summary | Total deposits, accounts count report |
| Close Account | Account permanently delete karna |
| Data Persistence | Data JSON file mein save hota hai (restart ke baad bhi rehta hai) |

---

## Project Structure

```
banking_system/
│
├── main.py               ← Entry point (yahan se program start karo)
├── app.py                ← Main controller (saare menu handlers)
├── README.md             ← Yeh file
│
├── models/               ← OOP classes
│   ├── __init__.py
│   ├── account.py        ← Account class (ek account ka blueprint)
│   └── bank.py           ← Bank class (saare accounts manage karta hai)
│
├── utils/                ← Helper functions
│   ├── __init__.py
│   ├── validators.py     ← Input validation functions
│   └── display.py        ← Console display / formatting functions
│
└── data/
    └── accounts.json     ← Auto-generated: accounts ka saved data
```

---

## How to Run

### Requirements
- Python 3.10 ya usse upar
- Koi extra library install nahi karni (sab built-in hai)

### Steps

```bash
# 1. Folder mein jao
cd banking_system

# 2. Program chalao
python main.py
```

---

## OOP Concepts Used

| Concept | Kahan Use Hua |
|---|---|
| **Class & Object** | `Account` aur `Bank` classes |
| **Encapsulation** | Private methods `_record_transaction`, `_save_data` |
| **Constructor** | `__init__` in Account & Bank |
| **`__str__` / `__repr__`** | Account ki pretty-print |
| **Exception Handling** | `ValueError`, `KeyError`, `PermissionError` |
| **Modular Design** | `models/`, `utils/` folders alag hain |
| **Data Structures** | Dictionary for accounts, List for transactions |
| **File I/O** | JSON persistence in `bank.py` |

---

## Account Rules

- **Savings Account**: Minimum balance Rs. 500
- **Current Account**: Minimum balance Rs. 1,000
- Account number format: `PB-XXXX` (e.g., PB-1001)
- Transactions chronologically stored hote hain

---

## Sample Usage Flow

```
1. Main Menu → [1] Open New Account
   Name: Ali Hassan
   Type: Savings
   Deposit: 5000
   → Account PB-1001 created

2. Main Menu → [2] Deposit
   Account: PB-1001
   Amount: 2000
   → Balance: Rs. 7,000

3. Main Menu → [3] Withdraw
   Account: PB-1001
   Amount: 1000
   → Balance: Rs. 6,000

4. Main Menu → [4] Transfer
   From: PB-1001 → To: PB-1002
   Amount: 500
```

---

*Built for Python Programming Coursework | OOP Principles Demonstrated*
