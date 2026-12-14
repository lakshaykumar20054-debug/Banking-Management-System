"""Banking Management System - console-based Python OOP project.

First-run demo credentials:
    Account number: 1002003001
    PIN: 1234

Account balance, PIN hash and transaction history are saved in account_data.json.
This is an educational demo, not real banking software.
"""

import hashlib
import json
import secrets
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).with_name("account_data.json")
DEFAULT_ACCOUNT_NUMBER = "1002003001"
DEFAULT_ACCOUNT_HOLDER = "Lakshay Kumar"
DEFAULT_PIN = "1234"
DEFAULT_BALANCE = 10000.00


def hash_pin(pin, salt=None):
    """Create a salted PIN hash for this educational application."""
    salt = salt or secrets.token_hex(16)
    pin_hash = hashlib.pbkdf2_hmac(
        "sha256", str(pin).encode("utf-8"), bytes.fromhex(salt), 200_000
    ).hex()
    return salt, pin_hash


class BankAccount:
    """Represents a single bank account and its transactions."""

    def __init__(
        self, account_number, account_holder, pin_salt, pin_hash_value,
        balance=10000.0, transactions=None
    ):
        self.account_number = account_number
        self.account_holder = account_holder
        self.__pin_salt = pin_salt
        self.__pin_hash = pin_hash_value
        self.balance = float(balance)
        self.transactions = transactions or []

    @classmethod
    def create_demo_account(cls):
        salt, pin_hash_value = hash_pin(DEFAULT_PIN)
        account = cls(
            DEFAULT_ACCOUNT_NUMBER, DEFAULT_ACCOUNT_HOLDER,
            salt, pin_hash_value, DEFAULT_BALANCE
        )
        account._record("Account opened", account.balance)
        return account

    @classmethod
    def from_dict(cls, data):
        return cls(
            account_number=data["account_number"],
            account_holder=data["account_holder"],
            pin_salt=data["pin_salt"],
            pin_hash_value=data["pin_hash"],
            balance=data["balance"],
            transactions=data["transactions"],
        )

    def to_dict(self):
        return {
            "account_number": self.account_number,
            "account_holder": self.account_holder,
            "pin_salt": self.__pin_salt,
            "pin_hash": self.__pin_hash,
            "balance": self.balance,
            "transactions": self.transactions,
        }

    def save(self):
        """Persist account data locally as JSON."""
        DATA_FILE.write_text(
            json.dumps(self.to_dict(), indent=4, ensure_ascii=False),
            encoding="utf-8",
        )

    def verify_pin(self, pin):
        _, entered_hash = hash_pin(pin, self.__pin_salt)
        return secrets.compare_digest(self.__pin_hash, entered_hash)

    def _record(self, transaction_type, amount):
        self.transactions.append({
            "date": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),
            "type": transaction_type,
            "amount": float(amount),
            "balance": self.balance,
        })

    def check_balance(self):
        return self.balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.balance += amount
        self._record("Deposit", amount)
        self.save()

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount
        self._record("Withdrawal", amount)
        self.save()

    def change_pin(self, old_pin, new_pin):
        if not self.verify_pin(old_pin):
            raise ValueError("Current PIN is incorrect.")
        new_pin = str(new_pin)
        if not new_pin.isdigit() or len(new_pin) != 4:
            raise ValueError("New PIN must contain exactly 4 digits.")
        if self.verify_pin(new_pin):
            raise ValueError("New PIN must be different from the current PIN.")
        self.__pin_salt, self.__pin_hash = hash_pin(new_pin)
        self._record("PIN changed", 0)
        self.save()

    def mini_statement(self, limit=5):
        return self.transactions[-limit:]


def load_account():
    """Load saved account data, or create the demo account on first run."""
    if DATA_FILE.exists():
        try:
            data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            return BankAccount.from_dict(data), False
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            raise RuntimeError(
                "Could not read account_data.json. Do not delete or edit it "
                "until you have made a backup. Error: " + str(error)
            ) from error

    account = BankAccount.create_demo_account()
    account.save()
    return account, True


def read_amount(prompt):
    """Read a valid positive monetary amount."""
    try:
        amount = float(input(prompt).strip())
    except ValueError:
        raise ValueError("Please enter a valid number.")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return round(amount, 2)


def show_statement(account):
    print("\\n" + "=" * 72)
    print("                              MINI STATEMENT")
    print("=" * 72)
    print(f"{'DATE & TIME':<23} {'TRANSACTION':<16} {'AMOUNT':>12} {'BALANCE':>14}")
    print("-" * 72)
    for item in account.mini_statement():
        print(
            f"{item['date']:<23} {item['type']:<16} "
            f"₹{item['amount']:>11.2f} ₹{item['balance']:>13.2f}"
        )
    print("=" * 72)


def banking_menu(account):
    while True:
        print("\\n" + "=" * 42)
        print("          WELCOME TO PYTHON BANK")
        print("=" * 42)
        print("1. Balance Inquiry")
        print("2. Cash Deposit")
        print("3. Cash Withdrawal")
        print("4. Change PIN")
        print("5. Mini Statement")
        print("6. Account Details")
        print("7. Exit")
        print("=" * 42)

        choice = input("Enter your choice (1-7): ").strip()

        try:
            if choice == "1":
                print(f"\\nAvailable Balance: ₹{account.check_balance():,.2f}")
            elif choice == "2":
                amount = read_amount("Enter deposit amount: ₹")
                account.deposit(amount)
                print(f"₹{amount:,.2f} deposited successfully.")
                print(f"Updated balance: ₹{account.balance:,.2f}")
            elif choice == "3":
                amount = read_amount("Enter withdrawal amount: ₹")
                account.withdraw(amount)
                print(f"Please collect your cash: ₹{amount:,.2f}")
                print(f"Remaining balance: ₹{account.balance:,.2f}")
            elif choice == "4":
                old_pin = input("Enter current PIN: ").strip()
                new_pin = input("Enter new 4-digit PIN: ").strip()
                account.change_pin(old_pin, new_pin)
                print("PIN changed successfully and saved.")
            elif choice == "5":
                show_statement(account)
            elif choice == "6":
                print("\\nACCOUNT DETAILS")
                print(f"Account Holder : {account.account_holder}")
                print(f"Account Number : {account.account_number}")
                print(f"Balance        : ₹{account.balance:,.2f}")
            elif choice == "7":
                print("\\nThank you for using Python Bank. Goodbye!")
                break
            else:
                print("Invalid choice. Please select a number from 1 to 7.")
        except (ValueError, OSError) as error:
            print(f"Error: {error}")

        input("\\nPress Enter to return to the main menu...")


def main():
    try:
        account, first_run = load_account()
    except RuntimeError as error:
        print(error)
        return

    print("=" * 42)
    print("       PYTHON BANKING MANAGEMENT")
    print("=" * 42)
    print(f"Demo Account Number: {account.account_number}")
    if first_run:
        print(f"First-run Demo PIN: {DEFAULT_PIN}")
        print("Your account data will now be saved in account_data.json.")
    else:
        print("Use your current PIN to log in.")
    print("=" * 42)

    for attempt in range(3):
        entered_account = input("\\nEnter account number: ").strip()
        entered_pin = input("Enter 4-digit PIN: ").strip()
        if (
            entered_account == account.account_number
            and account.verify_pin(entered_pin)
        ):
            print(f"\\nLogin successful. Welcome, {account.account_holder}!")
            banking_menu(account)
            return
        remaining = 2 - attempt
        if remaining:
            print(f"Incorrect account number or PIN. Attempts left: {remaining}")
        else:
            print("Too many incorrect attempts. Access denied.")


if __name__ == "__main__":
    main()
