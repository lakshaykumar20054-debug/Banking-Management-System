# Banking Management System

<p align="center">
  <img src="assets/banking-flow.svg" alt="Animated Banking Management System workflow" width="100%">
</p>

<p align="center">
  <strong>Python • Object-Oriented Programming • JSON Persistence</strong><br>
  A console-based ATM and banking workflow simulation built as a Python learning project.
</p>

---

## Project Overview

The Banking Management System simulates common ATM operations through a menu-driven Python application. It uses an object-oriented design and stores account information locally in a JSON file so that the balance and transaction history remain available after the program closes.

## Features

| Feature | Description |
|---|---|
| Login authentication | Account number and PIN verification with a maximum of three attempts |
| Balance inquiry | Displays the current account balance |
| Cash deposit | Validates and records positive deposit amounts |
| Cash withdrawal | Checks the available balance before withdrawal |
| PIN management | Changes the four-digit PIN after verifying the current PIN |
| Mini statement | Displays the latest five transactions with date and time |
| Account details | Displays the demo account information |
| Data persistence | Saves account details and transactions in a local JSON file |
| PIN protection | Stores a salted PBKDF2-HMAC SHA-256 PIN hash, not the plain PIN |

## Screenshots

<p align="center">
  <img src="screenshots/login-screen.png" alt="Application login screen" width="31%">
  <img src="screenshots/main-menu.png" alt="Banking application main menu" width="31%">
  <img src="screenshots/mini-statement.png" alt="Banking mini statement" width="31%">
</p>

*Screenshots are sample application views. Do not use real banking credentials or personal financial information.*

## Technology Stack

- **Language:** Python 3
- **Programming:** OOP, classes, objects and encapsulation
- **Storage:** JSON file handling
- **Security learning:** `hashlib`, `secrets` and salted PIN hashing
- **Core concepts:** Lists, dictionaries, exception handling, file handling, `datetime` and `pathlib`
- **Testing:** Python `unittest`

## Project Structure

```text
Banking-Management-System/
├── main.py
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
├── assets/
│   └── banking-flow.svg
├── screenshots/
│   ├── login-screen.png
│   ├── main-menu.png
│   └── mini-statement.png
└── tests/
    └── test_banking.py
```

> `account_data.json` is generated automatically on first run and is intentionally excluded from Git.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/lakshaykumar20054-debug/Banking-Management-System.git
cd Banking-Management-System
```

### 2. Run the application

Python 3 is required. The project uses only Python's standard library, so no external package installation is needed.

```bash
python main.py
```

### 3. First-run demo credentials

| Field | Demo value |
|---|---|
| Account number | `1002003001` |
| Initial PIN | `1234` |
| Opening balance | ₹10,000 |

The initial demo PIN is displayed only when the local account file is first created. If you change the PIN, use the new PIN on subsequent runs.

## Run the Automated Tests

From the project root, run:

```bash
python -m unittest discover -s tests -v
```

The test suite covers deposits, withdrawals, insufficient-balance handling, invalid deposit amounts and PIN-change persistence. Run the tests locally before treating the project as fully verified.

## Data Persistence

On first launch, the program creates `account_data.json` in the same folder as `main.py`. The file stores the demo account, salted PIN hash, current balance and transaction history. Successful deposits, withdrawals and PIN changes are saved automatically.

**Keep this file in the project folder.** Back it up before making manual changes. It is excluded from GitHub so your local account state is not published.

## Learning Outcomes

- Applying classes, objects and encapsulation in a practical Python project.
- Reading and writing structured data with JSON.
- Validating user input and handling common errors.
- Maintaining transaction history and timestamps.
- Writing automated unit tests for core account operations.

## Limitations & Responsible Use

This is an educational console application, **not production banking software**. It does not connect to a bank, use a production database, or provide enterprise-grade authentication, authorization, auditing or encryption. The PIN hashing implementation is a learning demonstration only. Never enter real banking credentials or personal financial information.

## Author

**Lakshay Kumar**  
[GitHub Profile](https://github.com/lakshaykumar20054-debug) · [Project Repository](https://github.com/lakshaykumar20054-debug/Banking-Management-System)
