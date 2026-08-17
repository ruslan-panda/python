# Создай класс Book, который моделирует книгу.
# Атрибуты:
# title: str — название
# author: str — автор
# pages: int — количество страниц
# current_page: int — текущая страница (по умолчанию 1)
# Методы:
# read(pages_count: int) -> None — прочитать N страниц
# Увеличить current_page на pages_count
# Если current_page > pages, установить его в pages и вывести "Книга прочитана!"
# get_progress() -> float — вернуть процент прочитанного (0-100)
# get_info() -> str — вернуть строку вида "Название: Python Basics, Автор: John Doe, Прогресс: 50%"

class Book:
    def __init__(self, title: str, author: str, pages: int, current_page : int=0):
        self.title: str = title
        self.author: str = author
        self.pages: int = pages
        self.current_page: int = current_page

    def read(self, pages_count: int) -> None:
        if self.current_page + pages_count >= self.pages:
            self.current_page: int = self.pages
            print("Книга прочитана")
            return
        self.current_page += pages_count

    def get_progress(self) -> float:
        return (self.current_page * 100) / self.pages

    def get_info(self) -> str:
        return f"Название: {self.title}, Автор: {self.author}, Прогресс {self.get_progress()}%"


book = Book("Python Basics", "John Doe", 200)
book.read(50)
print(book.get_progress())  # 25.0
print(book.get_info())  # "Название: Python Basics, Автор: John Doe, Прогресс: 25.0%"
