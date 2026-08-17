"""📦 Класс 1: Product (Товар)
Атрибуты:
_sku: str — артикул (уникальный код товара, protected)
_name: str — название (protected)
_price: float — цена (protected, с валидацией через @property)
_stock: int — количество на складе (protected, с валидацией через @property)
_category: str — категория товара (protected)
Требования:
SKU должен генерироваться автоматически через class-level счётчик (формат: SKU00001, SKU00002, ...)
Цена должна быть положительной (иначе ProductError)
Количество на складе должно быть неотрицательным (иначе ProductError)
Используй @property для price и stock с сеттерами, которые делают валидацию
Реализуй магические методы __str__ и __repr__
Методы:
restock(quantity: int) -> None — пополнить склад
Если quantity <= 0, выбросить StockError
Иначе увеличить _stock
sell(quantity: int) -> None — продать товар
Если quantity <= 0, выбросить StockError
Если quantity > _stock, выбросить StockError с сообщением "Недостаточно товара на складе"
Иначе уменьшить _stock
get_info() -> str — вернуть информацию о товаре"""


class ProductError(Exception):
    pass


class StockError(Exception):
    pass


class Product:
    counter: int = 0

    def __init__(self, name: str, price: float, stock: int, category: str):
        Product.counter += 1
        self._sku = f"SKU{Product.counter:05d}"
        self._name = name
        self.price = price
        self.stock = stock
        self._category = category

    def __str__(self):
        return f"{self._name} ({self._sku}) — {self.price} руб., остаток: {self.stock} шт."

    def __repr__(self):
        return (
            f"Product(name='{self._name}', price={self.price}, "
            f"stock={self.stock}, category='{self._category}')"
        )

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)):
            raise ProductError("Цена должна быть числом")
        if value <= 0:
            raise ProductError("Цена меньше 0")
        self._price = value

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, value):
        if value < 0:
            raise ProductError("Кол-во товара отрицательно")
        self._stock = value

    def restock(self, quantity: int) -> None:
        if quantity <= 0:
            raise StockError("Нельзя пополнить на такое кол-во")
        self.stock += quantity

    def sell(self, quantity: int) -> None:
        if quantity <= 0:
            raise StockError
        if quantity > self.stock:
            raise StockError("Недостаточно товара на складе")
        self.stock -= quantity

    def get_info(self) -> str:
        return f"Название:{self._name} Арт:{self._sku} Цена:{self.price} Кол-во:{self.stock} Категория:{self._category}"


"""📂 Класс 2: Category (Категория товаров)
Атрибуты:
_name: str — название категории (protected)
_products: list[Product] — список товаров в категории (protected, по умолчанию пустой)
Методы:
add_product(product: Product) -> None — добавить товар в категорию
Проверить, что product.category == self.name (иначе ProductError)
Проверить, что товар ещё не добавлен (по SKU)
remove_product(sku: str) -> None — удалить товар по SKU
get_total_stock() -> int — вернуть общее количество товаров в категории
get_total_value() -> float — вернуть общую стоимость всех товаров (цена × количество)
get_low_stock_products(threshold: int = 5) -> list[Product] — вернуть товары с остатком меньше threshold
Используй list comprehension
__len__() — вернуть количество товаров в категории"""


class Category():
    def __init__(self, name: str):
        self.name = name
        self.products: list[Product] = []

    def __len__(self):
        return len(self.products)

    def add_product(self, product: Product) -> None:
        if product._category != self.name:
            raise ProductError("Не та категория")
        for p in self.products:
            if p._sku == product._sku:
                raise ProductError("Товар уже в списке")
        self.products.append(product)

    def remove_product(self, sku: str) -> None:
        for i, p in enumerate(self.products):
            if p._sku == sku:
                del self.products[i]
                return
        raise ProductError(f"Товар с SKU {sku} не найден")

    def get_total_stock(self) -> int:
        return sum(product.stock for product in self.products)

    def get_total_value(self) -> float:
        return sum(product.price * product.stock for product in self.products)

    def get_low_stock_products(self, threshold: int = 5) -> list[Product]:
        return [p for p in self.products if p.stock < threshold]


"""🏢 Класс 3: Warehouse (Склад)
Атрибуты:
_name: str — название склада
_categories: dict[str, Category] — словарь категорий (ключ — название, значение — объект Category)
Методы:
add_category(category: Category) -> None — добавить категорию
Если категория с таким именем уже есть, выбросить ProductError
remove_category(name: str) -> None — удалить категорию по имени
add_product_to_category(product: Product, category_name: str) -> None — добавить товар в категорию
Если категории нет, выбросить ProductError
Иначе вызвать category.add_product(product)
find_product(sku: str) -> Product | None — найти товар по SKU во всех категориях
Используй циклы для поиска
get_statistics() -> dict[str, int | float] — вернуть статистику склада:
python"""


class Warehouse:
    def __init__(self, name: str, categories: dict[str, Category] | None = None):
        self.name = name
        self.categories = categories if categories is not None else {}

    def add_category(self, category: Category) -> None:
        if category.name in self.categories:
            raise ProductError(f"Категория '{category.name}' уже существует")
        self.categories[category.name] = category

    def remove_category(self, name: str) -> None:
        if name not in self.categories:
            raise ProductError(f"Категория '{name}' не найдена")
        del self.categories[name]

    def add_product_to_category(self, product: Product, category_name: str) -> None:
        if category_name not in self.categories:
            raise ProductError(f"Категория '{category_name}' не найдена")
        self.categories[category_name].add_product(product)

    def find_product(self, sku: str) -> Product | None:
        for cat in self.categories.values():
            for prod in cat.products:
                if prod._sku == sku:
                    return prod
        return None

    def get_statistics(self) -> dict[str, int | float]:
        return {
            "total_categories": len(self.categories),
            "total_products": sum(len(cat) for cat in self.categories.values()),
            "total_stock": sum(cat.get_total_stock() for cat in self.categories.values()),
            "total_value": sum(cat.get_total_value() for cat in self.categories.values()),
            "low_stock_count": sum(len(cat.get_low_stock_products(5)) for cat in self.categories.values())
        }


"""📊 Класс 4: WarehouseReport (Отчёт по складу)
Это вспомогательный класс для генерации отчётов.
Методы (все staticmethod):
generate_stock_report(warehouse: Warehouse) -> str — сгенерировать текстовый отчёт:
get_products_by_price_range(warehouse: Warehouse, min_price: float, max_price: float) -> list[Product]
Вернуть товары в заданном ценовом диапазоне
Используй list comprehension
get_most_expensive_product(warehouse: Warehouse) -> Product | None
Вернуть самый дорогой товар
Используй max() с key=lambda"""


class WarehouseReport:

    @staticmethod
    def generate_stock_report(warehouse: Warehouse) -> str:
        stats = warehouse.get_statistics()
        return (
            f"=== ОТЧЁТ ПО СКЛАДУ: {warehouse.name} ===\n"
            f"Категорий: {stats['total_categories']}\n"
            f"Товаров: {stats['total_products']}\n"
            f"Общий остаток: {stats['total_stock']}\n"
            f"Общая стоимость: {stats['total_value']:.2f}₽\n"
        )

    @staticmethod
    def get_products_by_price_range(warehouse: Warehouse, min_price: float, max_price: float) -> list['Product']:
        all_products = []
        for category in warehouse.categories.values():
            all_products.extend(category.products)
        return [
            product for product in all_products
            if min_price <= product.price <= max_price
        ]

    @staticmethod
    def get_most_expensive_product(warehouse: Warehouse) -> Product | None:
        all_products = []
        for category in warehouse.categories.values():
            all_products.extend(category.products)

        if not all_products:
            return None

        return max(all_products, key=lambda product: product.price)



# ==========================================
# ТЕСТИРОВАНИЕ СИСТЕМЫ
# ==========================================

print("=== Создание товаров ===")
try:
    iphone = Product("iPhone 15", 999.99, 10, "Электроника")
    macbook = Product("MacBook Pro", 1999.99, 5, "Электроника")
    tshirt = Product("Футболка", 29.99, 50, "Одежда")
    print(f"✅ {iphone}")
    print(f"✅ {macbook}")
    print(f"✅ {tshirt}")
except ProductError as e:
    print(f"❌ Ошибка: {e}")

print("\n=== Создание категорий ===")
electronics = Category("Электроника")
clothing = Category("Одежда")

print("\n=== Добавление товаров в категории ===")
try:
    electronics.add_product(iphone)
    electronics.add_product(macbook)
    clothing.add_product(tshirt)
    print(f"✅ В категории '{electronics.name}': {len(electronics)} товаров")
    print(f"✅ В категории '{clothing.name}': {len(clothing)} товаров")
except ProductError as e:
    print(f"❌ Ошибка: {e}")

print("\n=== Создание склада ===")
warehouse = Warehouse("Main Warehouse")
warehouse.add_category(electronics)
warehouse.add_category(clothing)
print(f"✅ {warehouse}")

print("\n=== Операции с товарами ===")
try:
    iphone.sell(3)
    print(f"✅ Продано 3 iPhone. Остаток: {iphone.stock}")
    macbook.restock(10)
    print(f"✅ Пополнено 10 MacBook. Остаток: {macbook.stock}")
except StockError as e:
    print(f"❌ Ошибка: {e}")

print("\n=== Статистика склада ===")
stats = warehouse.get_statistics()
for key, value in stats.items():
    print(f"{key}: {value}")

print("\n=== Отчёт по складу ===")
report = WarehouseReport.generate_stock_report(warehouse)
print(report)

print("\n=== Поиск товаров по цене ===")
expensive = WarehouseReport.get_products_by_price_range(warehouse, 500, 2000)
print(f"Товары от 500 до 2000₽: {len(expensive)}")
for product in expensive:
    print(f"  - {product._name}: {product.price:.2f}₽")

print("\n=== Самый дорогой товар ===")
most_expensive = WarehouseReport.get_most_expensive_product(warehouse)
if most_expensive:
    print(f"✅ {most_expensive._name}: {most_expensive.price:.2f}₽")
else:
    print("❌ Склад пуст")

print("\n=== Проверка ошибок ===")
try:
    Product("Bad Product", -100, 5, "Test")
except ProductError as e:
    print(f"✅ Ожидаемая ошибка: {e}")

try:
    iphone.sell(100)
except StockError as e:
    print(f"✅ Ожидаемая ошибка: {e}")