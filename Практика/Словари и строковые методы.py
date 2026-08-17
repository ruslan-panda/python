# Напиши функцию, которая принимает строку с текстом и возвращает словарь.
# Ключи — это уникальные слова в нижнем регистре, а значения — количество их повторений.
# Слова нужно очищать от знаков препинания в конце.
import string

punctuation = string.punctuation + "—…"
text_1 = "Кот ел траву, а кот спал. Кот был доволен."
text_2 = "Привет! Как дела? Я - Python-разработчик... И это круто!"
text_3 = ""
text_4 = "   \t\n  "
text_5 = ".,!?;:"
text_6 = "Он сказал: 'Привет!', но я не ответил."
text_7 = "Слова — это важно Очень важно!"
text_8 = "Python 3.12 вышел в 2023 году. Python 3.12 - лучший!"


def slov(s):
    n = [(word.strip(string.punctuation)).lower() for word in s.split()]
    otv = {}
    for i in n:
        if i not in otv:
            if i != "":
                otv[i] = 1
        else:
            otv[i] += 1
    return otv


print(slov(text_1))
print(slov(text_2))
print(slov(text_3))
print(slov(text_4))
print(slov(text_5))
print(slov(text_6))
print(slov(text_7))
print(slov(text_8))
