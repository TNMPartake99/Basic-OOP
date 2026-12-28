
import datetime as dt


class BankAccount:
    MIN_BALANCE = 100

    def __init__(self, accountOwner, availableBalance):
        self.owner = accountOwner
        self.__balance = availableBalance
        self.__transaction_log = []

    def deposit(self, amount):
        if self._validAmount(amount):
            self.__balance += amount
            self.__record_transaction("Deposit", amount)
        else:
            raise ValueError("Deposit must be greater than 0.")

    def withdraw(self, amount):
        if not self._validAmount(amount):
            raise ValueError("Invalid withdrawal amount.")

        if self.__balance - amount < self.MIN_BALANCE:
            raise ValueError("Insufficient available funds.")

        self.__balance -= amount
        self.__record_transaction("Withdrawal", amount)

    def transfer(self, recipient, amount):
        if not isinstance(recipient, BankAccount):
            raise TypeError("Recipient must be a BankAccount.")

        if recipient is self:
            raise ValueError("Cannot transfer money to yourself.")

        if not self._validAmount(amount):
            raise ValueError("Invalid transfer amount.")

        if self.__balance - amount < self.MIN_BALANCE:
            raise ValueError("Insufficient available funds.")

        self.__balance -= amount
        recipient.__balance += amount

        self.__record_transaction("Transfer Out", amount)
        recipient.__record_transaction("Transfer In", amount)

        print(f"Transferring ${amount:,.2f} from {self.owner} to {recipient.owner}.")

    def _validAmount(self, amount):
        return amount > 0

    def display_bank_balance(self):
        print(f"Hello {self.owner}, you have ${self.__balance:,.2f} in your account.")

    @property
    def getBalance(self):
        return self.__balance

    def __record_transaction(self, transaction_type, amount):
        transaction = {
            "type": transaction_type,
            "amount": amount,
            "balance": self.__balance,
            "timestamp": dt.datetime.now()
        }

        self.__transaction_log.append(transaction)

    def display_transaction_log(self):
        print(f"\nTransaction History: {self.owner}")
        print("-" * 70)
        print(f"{'Type':<15}{'Amount':>15}{'Balance':>15}{'Timestamp':>25}")
        print("-" * 70)

        for transaction in self.__transaction_log:
            print(
                f"{transaction['type']:<15}"
                f"{transaction['amount']:>15,.2f}"
                f"{transaction['balance']:>15,.2f}"
                f"{transaction['timestamp'].strftime('%Y-%m-%d %H:%M:%S'):>25}"
            )

        print("-" * 70)

    @staticmethod
    def validInterest(rate):
        return 0 <= rate <= 5


first_account = BankAccount("name_1", 955)
second_account = BankAccount("name_2", 250)

first_account.transfer(second_account, 450)

first_account.deposit(350)
first_account.deposit(200)
first_account.deposit(75)

first_account.display_bank_balance()
second_account.display_bank_balance()

first_account.display_transaction_log()
second_account.display_transaction_log()

print(BankAccount.validInterest(3))



#staticmethod designates a method that doesnt rely on another other method except any arguemnts that are passed into it