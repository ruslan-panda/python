"""👤 Класс 1: User (Пользователь)
Атрибуты (protected):
_user_id: int — уникальный ID (автоматическая генерация через class-level счётчик, формат: USER001, USER002, ...)
_name: str — имя
_email: str — email (с валидацией через @property)
_balance: float — баланс на счёте (по умолчанию 0.0, с валидацией через @property)
_subscriptions: list[Subscription] — список активных подписок
Требования:
Email должен содержать @ и . (иначе ValueError)
Баланс не может быть отрицательным (иначе PaymentError)
Используй @property для email и balance
Реализуй __str__ и __repr__
Методы:
add_money(amount: float) -> None — пополнить баланс
Если amount <= 0, выбросить PaymentError
get_active_subscriptions() -> list[Subscription] — вернуть список активных подписок
Используй list comprehension
get_total_monthly_spending() -> float — вернуть общую сумму ежемесячных трат
__len__() — вернуть количество активных подписок"""


class PaymentError(Exception):
    pass

class SubscriptionError(Exception):
    pass

class Subscription:
    pass


class User:
    counter : int = 0


    def __init__(self, name : str, email : str, balance : float, subscriptions : list[Subscription] | None):
        User.counter += 1
        self._user_id : str = f"USE{User.counter:05d}"
        self._name = name
        self.email = email
        self.balance = balance
        self._subscription = subscriptions if subscriptions is not None else []

    def __str__(self):
        return f"ID пользователя : {self._user_id}, имя : {self._name} почта : {self._email}, баланс : {self._balance}"

    def __repr__(self):
        return f"ID : {self._user_id}, name : {self._name} emal : {self._email}, balance : {self._balance}"

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, email):
        if "@" not in email:
            raise ValueError("Отсутствует @")
        self._email = email

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, balance):
        if balance < 0:
            raise PaymentError("Счёт не ожет быть отрицательным")
        self._balance = balance

    def add_money(self, amount: float) -> None:
        if amount <= 0:
            raise PaymentError("Можно пополниться только на число большее чем ноль")
        self._balance += amount


    def get_active_subscriptions(self) -> list[Subscription]:
        return [sub for sub in self._subscription]


    def get_total_monthly_spending(self) -> float:
        pass

    def __len__(self):
        return len(self._subscription)


"""💎 Класс 2: Plan (Тарифный план)
Атрибуты (protected):
_name: str — название плана (например, "Basic", "Premium")
_price: float — ежемесячная цена
_features: list[str] — список возможностей (например, ["HD видео", "Без рекламы"])
Требования:
Цена должна быть положительной (иначе SubscriptionError)
Используй @property для price
Реализуй __str__ и __repr__
Методы:
has_feature(feature: str) -> bool — проверить, есть ли возможность в плане
Используй in оператор"""

class Plan():
    def __init__(self, name : str, price : float, features : list[str] | None):
        self._name = name
        self.price = price
        self._features = features if features is not None else []

    def __str__(self):
        return f"Название : {self._name} Цена : {self._price} Преимущества : {[f for f in self._features]}"

    def __repr__(self):
        return f"name : {self._name}, price : {self._price}, features : {self._features}"

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, price):
        if price <= 0:
            raise SubscriptionError("Сумма должна быть положительна")
        self._price = price

    def has_feature(self, feature: str) -> bool:
        if feature in self._features:
            return True
        return False
