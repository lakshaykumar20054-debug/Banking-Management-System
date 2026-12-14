"""Banking Management System - console-based Python OOP project.

Demo credentials:
    Account number: 1002003001
    PIN: 1234

This is an educational demo. Data is stored in memory and resets when the
program exits. Do not use real banking credentials or financial data.
"""

from datetime import datetime


class BankAccount:
    """Represents a single bank account and its transactions."""

    def __init__(self, account_number, account_holder, pin, balance=10000.0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.__pin = str(pin)
        self.balance = float(balance)
        self.transactions = []
        self._record("Account opened", self.balance)

    def verify_pin(self, pin):
        return self.__pin == str(pin)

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

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount
        self._record("Withdrawal", amount)

    def change_pin(self, old_pin, new_pin):
        if not self.verify_pin(old_pin):
            raise ValueError("Current PIN is incorrect.")
        new_pin = str(new_pin)
        if not new_pin.isdigit() or len(new_pin) != 4:
            raise ValueError("New PIN must contain exactly 4 digits.")
        if new_pin == self.__pin:
            raise ValueError("New PIN must be different from the current PIN.")
        self.__pin = new_pin

    def mini_statement(self, limit=5):
        return self.transactions[-limit:]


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
    print("\n" + "=" * 62)
    print("                    MINI STATEMENT")
    print("=" * 62)
    print(f"{'DATE & TIME':<23} {'TRANSACTION':<16} {'AMOUNT':>10} {'BALANCE':>11}")
    print("-" * 62)
    for item in account.mini_statement():
        print(
            f"{item['date']:<23} {item['type']:<16} "
            f"₹{item['amount']:>9.2f} ₹{item['balance']:>10.2f}"
        )
    print("=" * 62)


def banking_menu(account):
    while True:
        print("\n" + "=" * 42)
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
                print(f"\nAvailable Balance: ₹{account.check_balance():,.2f}")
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
                print("PIN changed successfully.")
            elif choice == "5":
                show_statement(account)
            elif choice == "6":
                print("\nACCOUNT DETAILS")
                print(f"Account Holder : {account.account_holder}")
                print(f"Account Number : {account.account_number}")
                print(f"Balance        : ₹{account.balance:,.2f}")
            elif choice == "7":
                print("\nThank you for using Python Bank. Goodbye!")
                break
            else:
                print("Invalid choice. Please select a number from 1 to 7.")
        except ValueError as error:
            print(f"Error: {error}")

        input("\nPress Enter to return to the main menu...")


def main():
    # Sample account for demonstration only.
    account = BankAccount(
        account_number="1002003001",
        account_holder="Lakshay Kumar",
        pin="1234",
        balance=10000.00,
    )

    print("=" * 42)
    print("       PYTHON BANKING MANAGEMENT")
    print("=" * 42)
    print("Demo Account Number: 1002003001")
    print("Demo PIN: 1234")

    for attempt in range(3):
        entered_account = input("\nEnter account number: ").strip()
        entered_pin = input("Enter 4-digit PIN: ").strip()
        if entered_account == account.account_number and account.verify_pin(entered_pin):
            print(f"\nLogin successful. Welcome, {account.account_holder}!")
            banking_menu(account)
            return
        remaining = 2 - attempt
        if remaining:
            print(f"Incorrect account number or PIN. Attempts left: {remaining}")
        else:
            print("Too many incorrect attempts. Access denied.")


if __name__ == "__main__":
    main()
