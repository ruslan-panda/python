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

import datetime

class DateError(Exception):
    pass


class PaymentError(Exception):
    pass


class SubscriptionError(Exception):
    pass



class User:
    counter: int = 0

    def __init__(self, name: str, email: str, balance: float, subscriptions: list["Subscription"] | None):
        User.counter += 1
        self._user_id: int = User.counter
        self._name = name
        self.email = email
        self.balance = balance
        self._subscriptions = subscriptions if subscriptions is not None else []

    def get_display_id(self) -> str:
        return f"USER{self._user_id:03d}"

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

    def get_active_subscriptions(self) -> list["Subscription"]:
        return [sub for sub in self._subscriptions if sub._is_active]

    def get_total_monthly_spending(self) -> float:
        pass

    def __len__(self):
        return len(self._subscriptions)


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


class Plan:
    def __init__(self, name: str, price: float, features: list[str] | None):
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


"""🔄 Класс 3: Subscription (Подписка)
Атрибуты (protected):
_user: User — пользователь
_plan: Plan — тарифный план
_start_date: str — дата начала (формат "YYYY-MM-DD")
_is_active: bool — активна ли подписка (по умолчанию True)
_auto_renew: bool — автопродление (по умолчанию True)
Требования:
Реализуй __str__ и __repr__
Методы:
cancel() -> None — отменить подписку
Установить _is_active = False
renew() -> bool — продлить подписку
Если _auto_renew = False, вернуть False
Иначе проверить, хватает ли баланса у пользователя
Если хватает — списать деньги и вернуть True
Если нет — выбросить PaymentError
get_info() -> str — вернуть информацию о подписке"""


class Subscription:
    def __init__(self, user: User, plan: Plan, start_date: str, is_active: bool | None, auto_renew: bool | None):
        self._user = user
        self._plan = plan
        self.start_date = start_date
        self._is_active = is_active if is_active is not None else True
        self._auto_renew = auto_renew if auto_renew is not None else True

    def __str__(self):
        return (f"Пользователь {self._user} с планом {self._plan} начавшимся {self.start_date}"
                f" активна {self._is_active} автопродление {self._auto_renew}")

    def __repr__(self):
        return (f"User : {self._user}, Plan : {self._plan}, "
                f"Start Date : {self._start_date}, Active : {self._is_active}, Auro Renew : {self._auto_renew}")

    def cancel(self) -> None:
        if not self._is_active:
            raise SubscriptionError("Подписка и так отменена")
        self._is_active = False

    def renew(self) -> bool:
        if not self._auto_renew:
            return False
        if self._user.balance < self._plan.price:
            raise PaymentError("Недостаточно средств")
        self._user.balance -= self._plan.price
        return True

    def get_info(self):
        return f"Информация о подписке"


    @property
    def start_date(self):
        return self._start_date

    @start_date.setter
    def start_date(self, date):
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            raise DateError("Неверный формат даты")
        self._start_date = date
