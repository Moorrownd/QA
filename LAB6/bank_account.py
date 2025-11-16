from decimal import Decimal, InvalidOperation

class BankAccount:
    def __init__(self, owner: str, initial_balance=0):
        if not owner:
            raise ValueError("Имя владельца не может быть пустым")
        self.owner = owner
        try:
            self.balance = Decimal(initial_balance)
        except (InvalidOperation, TypeError):
            raise ValueError("Начальный баланс должен быть числом")
        self.is_active = True

    def deposit(self, amount):
        # положить денюжку
        self._ensure_active()
        amount = Decimal(amount)
        if amount <= 0:
            raise ValueError("Сумма депозита должна быть положительной")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        # снять деньгу
        self._ensure_active()
        amount = Decimal(amount)
        if amount <= 0:
            raise ValueError("Сумма снятия должна быть положительной")
        if amount > self.balance:
            raise ValueError("Недостаточно средств")
        self.balance -= amount
        return self.balance

    def transfer(self, amount, target_account: "BankAccount"):
        # перевод
        if not isinstance(target_account, BankAccount):
            raise TypeError("Целевой аккаунт должен быть BankAccount")
        self._ensure_active()
        target_account._ensure_active()
        self.withdraw(amount)
        target_account.deposit(amount)
        return self.balance, target_account.balance

    def accrue_interest(self, rate_percent):
        # начисление процента на остаток
        self._ensure_active()
        rate = Decimal(rate_percent) / Decimal(100)
        if rate < 0:
            raise ValueError("Процент не может быть отрицательным")
        interest = self.balance * rate
        self.balance += interest
        return self.balance

    def close_account(self):
        # закрыть счет
        self.is_active = False

    def reopen_account(self):
        # открыть счет который был закрыт
        self.is_active = True

    def _ensure_active(self):
        # убедиться что аккаунт открыт
        if not self.is_active:
            raise RuntimeError("Операция невозможна: счет закрыт")