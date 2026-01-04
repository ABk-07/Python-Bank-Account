# Bank Account Project

This is a simple Python project that demonstrates how to create and manage a bank account using object‑oriented programming (OOP).

## Features

- Create an account with:
  - Account number
  - Account holder name
  - Initial balance (default is 0.0)
- Deposit money into the account
- Withdraw money (with balance check)
- Check current balance

## Code Overview

The project defines an `Account` class with the following methods:

- `deposit(amount: float)`  
  Adds money to the account if the amount is positive.

- `withdraw(amount: float)`  
  Deducts money if sufficient funds are available.

- `check_balance()`  
  Returns the current balance.

