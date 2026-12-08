# ATM Simulator

A console-based Python application that simulates core Automated Teller Machine (ATM) operations with PIN authentication and input validation.

## Features

- PIN verification with a maximum of 3 attempts (locks account after 3 failed attempts)
- Balance inquiry
- Cash deposit with positive-amount validation
- Cash withdrawal with insufficient-balance checking
- Menu-driven loop until exit

## Concepts Used

- Variables and data types
- User input and output
- Conditional statements (`if-elif-else`)
- Nested `while` loops
- Arithmetic, comparison, and logical operators

## How to Run

```bash
python atm_simulator.py
```

> Default demo PIN in the script: `1234` (starting balance: `1000`).
