# Bank Account Management System

An Object-Oriented Python project demonstrating **encapsulation** through a menu-driven bank account management application.

## Features

- Check account balance with PIN verification
- Deposit money with positive-amount validation
- Withdraw money with PIN and sufficient-balance checks
- Change 4-digit account PIN
- Display account holder details

## OOP Concepts Used

- Class (`BankAccount`) and object creation
- Constructor (`__init__`)
- **Encapsulation** with private attributes (`__account_holder`, `__pin`, `__balance`)
- Name mangling and controlled access via getter/mutator methods (`get_balance`, `deposit`, `withdraw`, `set_pin`)
- Menu-driven `while` loop and conditionals

## How to Run

```bash
python bank_account_management_system.py
```

> Default demo PIN in the script: `1234` (starting balance: `Rs. 5000`).
