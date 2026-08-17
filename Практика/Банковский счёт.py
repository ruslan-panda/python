# Создай класс BankAccount, который моделирует банковский счёт.
# Атрибуты:
# owner: str — имя владельца
# balance: float — баланс (по умолчанию 0.0)
# методы:
# deposit(amount: float) -> None — пополнить счёт
# Если amount <= 0, вывести "Сумма должна быть положительной"
# withdraw(amount: float) -> None — снять деньги
# Если amount > balance, вывести "Недостаточно средств"
# Иначе уменьшить баланс
# get_info() -> str — вернуть строку вида "Владелец: John, Баланс: 1000.0"

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner: str = owner
        self.balance: float = balance

    def deposit(self, amount:float) -> None:
        if amount <= 0:
            print("Сумма должна быть положительной")
            return
        self.balance += amount

    def withdraw(self, amount : float) -> None:
        if amount > self.balance:
            print("Недостаточно средств")
            return
        self.balance -= amount

    def get_info(self) -> str:
        return f"Вдажелец: {self.owner}, Баланс: {self.balance}"


account = BankAccount("John")
account.deposit(1000)
account.withdraw(300)
print(account.get_info())  # "Владелец: John, Баланс: 700.0"
