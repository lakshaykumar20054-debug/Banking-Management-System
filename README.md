# Banking Management System

A console-based Banking Management System built with **Python** and **Object-Oriented Programming (OOP)**. The application simulates basic ATM and banking operations through a simple menu-driven interface.

## Features

- Account number and PIN authentication (maximum 3 attempts)
- Balance inquiry
- Cash deposit with amount validation
- Cash withdrawal with insufficient-balance validation
- Change 4-digit PIN
- Mini statement showing the latest 5 transactions
- Account details
- Input validation and exception handling
- Transaction timestamps

## Technology Used

- Python 3
- Object-Oriented Programming (classes and objects)
- Encapsulation
- Lists and dictionaries
- Exception handling
- `datetime` module

## Project Structure

```text
Banking-Management-System/
├── main.py
├── README.md
└── .gitignore
```

## How to Run

1. Install Python 3 on your computer.
2. Clone this repository:

   ```bash
   git clone https://github.com/lakshaykumar20054-debug/Banking-Management-System.git
   ```

3. Open the project folder:

   ```bash
   cd Banking-Management-System
   ```

4. Run the application:

   ```bash
   python main.py
   ```

## Demo Login

| Field | Demo Value |
|---|---|
| Account Number | `1002003001` |
| PIN | `1234` |
| Opening Balance | ₹10,000 |

Use only these sample credentials to explore the project.

## Learning Outcomes

This project demonstrates how to:
- Design a class to represent a bank account.
- Use encapsulation to protect the account PIN.
- Create reusable methods for deposits, withdrawals and PIN changes.
- Validate user input and handle errors.
- Maintain a simple transaction history.

## Important Note

This is a beginner-level educational project, **not real banking software**. It does not connect to a bank, use a database, encrypt credentials, or persist data. The sample account and transaction history are stored in memory and reset when the program exits. Never enter real banking credentials or personal financial information.

## Author

Lakshay Kumar

[GitHub Profile](https://github.com/lakshaykumar20054-debug)
