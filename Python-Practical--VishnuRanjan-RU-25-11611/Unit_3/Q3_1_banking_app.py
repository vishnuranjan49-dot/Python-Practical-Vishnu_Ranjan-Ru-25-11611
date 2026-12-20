# Name:  Vishnu Ranjan
# Roll Number (ERP): RU-25-11611
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application

from datetime import datetime


class BankAccount:
    # Class variables
    total_accounts = 0
    interest_rate = 4.0          # percent per year

    def __init__(self, account_number, holder, opening_balance=0.0):
        self._account_number = account_number      # protected
        self.holder = holder
        self.__balance = float(opening_balance)    # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ----- helpers -----
    def _log(self, kind, amount):
        stamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.history.append((stamp, kind, amount, self.__balance))

    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    # ----- operations -----
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.__balance += amount
        self._log("DEPOSIT", amount)
        print(f"Deposited {amount:.2f}. New balance: {self.__balance:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:            # overdraft protection
            print("Insufficient funds! Overdraft not allowed.")
            return False
        self.__balance -= amount
        self._log("WITHDRAW", amount)
        print(f"Withdrew {amount:.2f}. New balance: {self.__balance:.2f}")
        return True

    def transfer(self, other, amount):
        if other is self:
            print("Cannot transfer to the same account.")
            return False
        if amount <= 0 or amount > self.__balance:
            print("Transfer failed: invalid amount or insufficient funds.")
            return False
        self.__balance -= amount
        other._BankAccount__balance += amount   # same class, so access is allowed
        self._log(f"TRANSFER OUT to {other.account_number}", amount)
        other._log(f"TRANSFER IN from {self.account_number}", amount)
        print(f"Transferred {amount:.2f} to {other.account_number}.")
        return True

    def show_history(self):
        print(f"\nHistory for {self.holder} ({self._account_number})")
        print(f"{'Time':<21}{'Type':<30}{'Amount':>10}{'Balance':>12}")
        for stamp, kind, amt, bal in self.history:
            print(f"{stamp:<21}{kind:<30}{amt:>10.2f}{bal:>12.2f}")

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self._log("INTEREST", interest)
        print(f"Interest {interest:.2f} added. Balance: {self.__balance:.2f}")

    # ----- class / static methods -----
    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            print("Rate cannot be negative.")
            return
        cls.interest_rate = rate
        print(f"Bank interest rate updated to {rate}%")

    @staticmethod
    def is_valid_account_number(number):
        # Valid: 'AC' followed by exactly 6 digits
        return len(number) == 8 and number[:2] == "AC" and number[2:].isdigit()


accounts = {}


def get_account(prompt):
    number = input(prompt).strip().upper()
    if number not in accounts:
        print("Account not found.")
        return None
    return accounts[number]


def read_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("Invalid amount.")
        return None


def main():
    while True:
        print("\n===== BANKING APPLICATION =====")
        print("1. Create account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. Check balance")
        print("6. Transaction history")
        print("7. Update interest rate")
        print("8. Apply interest to an account")
        print("9. Bank summary")
        print("0. Exit")
        ch = input("Choice: ").strip()

        if ch == "1":
            number = input("New account number (format AC123456): ").strip().upper()
            if not BankAccount.is_valid_account_number(number):
                print("Invalid format. Use 'AC' + 6 digits.")
            elif number in accounts:
                print("Account already exists.")
            else:
                name = input("Holder name: ").strip()
                amt = read_amount("Opening balance: ")
                if amt is not None and amt >= 0:
                    accounts[number] = BankAccount(number, name, amt)
                    print("Account created.")
        elif ch == "2":
            acc = get_account("Account number: ")
            amt = read_amount("Amount: ") if acc else None
            if acc and amt is not None:
                acc.deposit(amt)
        elif ch == "3":
            acc = get_account("Account number: ")
            amt = read_amount("Amount: ") if acc else None
            if acc and amt is not None:
                acc.withdraw(amt)
        elif ch == "4":
            src = get_account("From account: ")
            dst = get_account("To account: ") if src else None
            amt = read_amount("Amount: ") if src and dst else None
            if src and dst and amt is not None:
                src.transfer(dst, amt)
        elif ch == "5":
            acc = get_account("Account number: ")
            if acc:
                print(f"Balance: {acc.get_balance():.2f}")
        elif ch == "6":
            acc = get_account("Account number: ")
            if acc:
                acc.show_history()
        elif ch == "7":
            rate = read_amount("New interest rate (%): ")
            if rate is not None:
                BankAccount.set_interest_rate(rate)
        elif ch == "8":
            acc = get_account("Account number: ")
            if acc:
                acc.add_interest()
        elif ch == "9":
            print("Total accounts:", BankAccount.total_accounts)
            print("Interest rate :", BankAccount.interest_rate, "%")
        elif ch == "0":
            print("Thank you for banking with us!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
