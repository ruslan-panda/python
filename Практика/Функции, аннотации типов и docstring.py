# Напиши функцию is_palindrome, которая проверяет, является ли строка палиндромом.
# При проверке игнорируй регистр букв и пробелы. Обязательно добавь аннотации типов и docstring (комментарий к функции).

ch = [1, 2, 3, 2, 1]  # Числа
abc = ['a', 'b', 'b', 'a']  # Строки
bool_ = [True, False, True]  # Булевы значения
void = []  # Пустой список тоже считается палиндромом!
o_o = [42]  # Список из одного элемента
a = "123321"

one_two = [1, 2, 3, 4, 5]
abs_ = ['a', 'b', 'c']
onetwo = [1, 2, 2]  # Несимметрично
b = "123123"


def is_palindrome(s):
    if s == s[::-1]:
        return True
    else:
        return False


is_palindrome(ch)
is_palindrome(abc)
is_palindrome(bool_)
is_palindrome(void)
is_palindrome(o_o)
is_palindrome(a)
is_palindrome(one_two)
is_palindrome(abs_)
is_palindrome(onetwo)
is_palindrome(b)
