# Напиши функцию analyze_text(text: str) -> dict[str, int | float | str],
# которая принимает текст и возвращает словарь со следующей статистикой:Ключи словаря:
# "total_words" — общее количество слов (int)
# "unique_words" — количество уникальных слов (int)
# "most_common" — самое частое слово (str). Если таких несколько — любое из них
# "longest_word" — самое длинное слово (str). Если таких несколько — любое из них
# "avg_word_length" — средняя длина слова (float), округлённая до 2 знаков
# Требования:
# Слова нужно очищать от знаков препинания (включая русские — и …)
# Регистр игнорировать (приводить к нижнему)
# Пустые строки после очистки — игнорировать
# Если текст пустой или не содержит слов — вернуть словарь с нулевыми значениями и пустыми строками
# Используй list comprehension где это уместно
# Добавь type hints и docstring
import string

string.punctuation += "—"
string.punctuation += "…"


def analyze_text(text: str):
    info = {"total_words": 0, "unique_words": 0, "most_common": '', "longest_word": '', "avg_word_length": 0}
    text_: list[str] = [(word.strip(string.punctuation)).lower() for word in text.split() if
                        word not in string.punctuation]
    text_ = [i for i in text_ if i != ""]
    if text_ != []:
        info["total_words"] = len(text_)
        text_set: set[str] = {i for i in text_}
        info["unique_words"] = len(text_set)
        vsp = {}
        for i in text_:
            if i not in vsp:
                vsp[i] = 1
            else:
                vsp[i] += 1
        info["most_common"] = max(vsp, key=vsp.get)
        max_len = (0, '')
        for i in text_set:
            if len(i) > max_len[0]:
                max_len = (len(i), i)
        info["longest_word"] = max_len[1]
        info["avg_word_length"] = round(sum(len(i) for i in text_) / len(text_), 2)
        return info
    else:
        return info


text_1 = "Кот ел траву, а кот спал. Кот был доволен."
text_2 = ""  # Пустая строка
text_3 = "   \t\n  "  # Только пробелы
text_4 = ".,!?;:"  # Только знаки препинания
text_5 = "Слова — это важно… Очень важно!"  # Русские знаки
text_6 = "Hello hello HELLO"  # Проверка регистра
text_7 = "a bb ccc dddd"  # Разная длина слов
print(analyze_text(text_1))
print(analyze_text(text_2))
print(analyze_text(text_3))
print(analyze_text(text_4))
print(analyze_text(text_5))
print(analyze_text(text_6))
print(analyze_text(text_7))
