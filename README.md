# Banking Management System

A console-based Banking Management System built with **Python**, **Object-Oriented Programming (OOP)** and **JSON file storage**. The application simulates basic ATM and banking operations through a simple menu-driven interface.

## Features

- Account number and PIN authentication (maximum 3 attempts)
- Balance inquiry
- Cash deposit and withdrawal
- Change 4-digit PIN
- Mini statement showing the latest 5 transactions
- Account details
- Input validation and exception handling
- Transaction timestamps
- Persistent local storage using a JSON file
- PIN stored as a salted hash rather than plain text

## Application Screenshots

### Login Screen
The account number is blurred in this screenshot for privacy.

![Login Screen](screenshots/login-screen.png)

### Main Menu
The menu provides access to the available banking operations.

![Main Menu](screenshots/main-menu.png)

### Mini Statement
The sample statement shows an opening balance, PIN change, deposit and withdrawal. The displayed final balance is ₹11,500.

![Mini Statement](screenshots/mini-statement.png)

## Technology Used

- Python 3
- Object-Oriented Programming (classes and objects)
- Encapsulation
- JSON file handling
- hashlib and secrets for salted PIN hashing
- Lists and dictionaries
- Exception handling
- datetime and pathlib modules

## Project Structure

    Banking-Management-System/
    ├── main.py
    ├── account_data.json  # Created automatically when the app runs
    ├── README.md
    ├── screenshots/
    │   ├── login-screen.png
    │   ├── main-menu.png
    │   └── mini-statement.png
    └── .gitignore

## How to Run

1. Install Python 3 on your computer.
2. Clone this repository:

       git clone https://github.com/lakshaykumar20054-debug/Banking-Management-System.git

3. Open the project folder:

       cd Banking-Management-System

4. Run the application:

       python main.py

## First-Run Demo Login

| Field | Demo Value |
|---|---|
| Account Number | 1002003001 |
| Initial PIN | 1234 |
| Opening Balance | ₹10,000 |

The initial PIN is shown only when the app creates the account data file for the first time. After changing the PIN, use your new PIN on the next run.

## Data Persistence

When the application runs for the first time, it automatically creates account_data.json in the same folder as main.py. The account balance, salted PIN hash and transaction history are saved there. Deposits, withdrawals and PIN changes are saved automatically, so the data remains available after closing and reopening the program.

**Important:** Keep account_data.json in the same folder as main.py. Do not delete it if you want to retain your current PIN, balance and transaction history. The file is excluded from GitHub through .gitignore, so your local account data is not uploaded to the repository.

## Learning Outcomes

This project demonstrates how to:
- Design a class to represent a bank account.
- Use encapsulation to protect PIN-related data.
- Save and load structured data using JSON.
- Create reusable methods for deposits, withdrawals and PIN changes.
- Validate user input and handle errors.
- Maintain a transaction history across program restarts.

## Important Note

This is a beginner-level educational project, **not real banking software**. It does not connect to a bank or use a production database or authentication system. PIN hashing is included as a learning example and does not make this application suitable for real financial use. Never enter real banking credentials or personal financial information.

## Author

Lakshay Kumar

[GitHub Profile](https://github.com/lakshaykumar20054-debug)
