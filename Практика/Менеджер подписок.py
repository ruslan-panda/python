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

class User:
    counter : int = 0


    def __init__(self, name : str, email : str, balance : float, subscriptions : list[Subscription] | None):
        User.counter += 1
        self._user_id : str = f"USE{User.counter:05d}"
        self._name = name
        self._email = email
        self._balance = balance
        self._subscription = subscriptions if subscriptions is not None else []


class Subscription:
    pass