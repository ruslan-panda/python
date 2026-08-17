#Напиши две функции:
#Функция 1: validate_numbers(numbers: list[int | float]) -> None
#Проверяет список чисел и выбрасывает исключения в следующих случаях:
#Если передан не список → TypeError("Ожидается список чисел")
#Если список пустой → ValueError("Список не может быть пустым")
#Если в списке есть не-числа → TypeError("Все элементы должны быть числами")
#Функция 2: calculate_statistics(numbers: list[int | float]) -> dict[str, float]
#Принимает список чисел и возвращает словарь со статистикой:
#"count" — количество элементов
#"sum" — сумма
#"mean" — среднее арифметическое
#"min" — минимальное значение
#"max" — максимальное значение
#"range" — разница между max и min
#"evens_count" — количество чётных чисел (используй list comprehension)
#"positives_sum" — сумма положительных чисел (используй list comprehension)
#Требования:
#calculate_statistics должна вызывать validate_numbers в начале для проверки входных данных
#Все значения в возвращаемом словаре — числа (int или float)
#Добавь type hints и docstring к обеим функциям
#Напиши блок try/except снаружи, который вызывает функцию и обрабатывает возможные ошибки

def validate_numbers(numbers: list[int | float]) -> None:
    if not isinstance(numbers, list):
        raise TypeError("Ожидается список чисел")
    if not numbers:
        raise ValueError("Список не может быть пустым")
    for number in numbers:
        if not isinstance(number, (int, float)):
            raise TypeError("Все элементы должны быть числами")


def calculate_statistics(numbers: list[int | float]) -> dict[str, int | float]:
    validate_numbers(numbers)
    stat : dict[str , float | int]= {
            "count": len(numbers),
            "sum": sum(numbers),
            "mean": sum(numbers) / len(numbers),
            "min": min(numbers),
            "max": max(numbers),
            "range": max(numbers) - min(numbers),
            "evens_count": len([i for i in numbers if i % 2 == 0]),
            "positives_sum": sum([i for i in numbers if i > 0])
    }
    return stat

test_cases = [
    ("Нормальный список", [1, 2, 3, 4, 5]),
    ("Пустой список", []),
    ("Не список", "это строка, а не список"),
    ("Список со строкой", [1, 2, "три", 4]),
    ("Список с None", [1, 2, None, 4])
]

for description, data in test_cases:
    print(f"\n--- Тест: {description} ---")
    print(f"Входные данные: {data}")
    try:
        result = calculate_statistics(data)
        print(f"✅ Успех: {result}")
    except (TypeError, ValueError) as e:
        # Ловим обе возможные ошибки и выводим их текст
        print(f"❌ Ошибка: {e}")