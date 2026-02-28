class Book:
    """
    Базовый класс Книги.
    """

    def __init__(self, name: str, author: str):
        self._name = name
        self._author = author

    @property
    def name(self):
        """Свойство для получения названия книги (только для чтения)"""
        return self._name

    @property
    def author(self):
        """Свойство для получения автора книги (только для чтения)"""
        return self._author

    def __str__(self):
        """Строковое представление для пользователя"""
        return f"Книга '{self.name}'. Автор: {self.author}"

    def __repr__(self):
        """Официальное строковое представление для разработчика"""
        return f"{self.__class__.__name__}(name='{self.name}', author='{self.author}')"


class PaperBook(Book):
    """
    Класс для бумажной книги. Наследуется от Book.
    """

    def __init__(self, name: str, author: str, pages: int):
        super().__init__(name, author)
        self.pages = pages  # Используем сеттер для проверки

    @property
    def pages(self):
        """Свойство для получения количества страниц"""
        return self._pages

    @pages.setter
    def pages(self, value):
        """Сеттер с проверкой количества страниц"""
        if not isinstance(value, int):
            raise TypeError("Количество страниц должно быть целым числом")
        if value <= 0:
            raise ValueError("Количество страниц должно быть положительным числом")
        self._pages = value

    def __repr__(self):
        """Переопределяем __repr__ для включения специфичных атрибутов"""
        return f"{self.__class__.__name__}(name='{self.name}', author='{self.author}', pages={self.pages})"


class AudioBook(Book):
    """
    Класс для аудиокниги. Наследуется от Book.
    """

    def __init__(self, name: str, author: str, duration: float):
        super().__init__(name, author)
        self.duration = duration  # Используем сеттер для проверки

    @property
    def duration(self):
        """Свойство для получения длительности аудиокниги"""
        return self._duration

    @duration.setter
    def duration(self, value):
        """Сеттер с проверкой длительности"""
        if not isinstance(value, (int, float)):
            raise TypeError("Длительность должна быть числом")
        if value <= 0:
            raise ValueError("Длительность должна быть положительным числом")
        self._duration = float(value)

    def __repr__(self):
        """Переопределяем __repr__ для включения специфичных атрибутов"""
        return f"{self.__class__.__name__}(name='{self.name}', author='{self.author}', duration={self.duration})"


# Пример использования
if __name__ == "__main__":
    # Создаем экземпляры
    paper_book = PaperBook("Война и мир", "Лев Толстой", 1300)
    audio_book = AudioBook("1984", "Джордж Оруэлл", 11.5)

    # Демонстрация __str__ (унаследован от Book)
    print(str(paper_book))  # Книга 'Война и мир'. Автор: Лев Толстой
    print(str(audio_book))  # Книга '1984'. Автор: Джордж Оруэлл

    # Демонстрация __repr__ (переопределен в каждом классе)
    print(repr(paper_book))  # PaperBook(name='Война и мир', author='Лев Толстой', pages=1300)
    print(repr(audio_book))  # AudioBook(name='1984', author='Джордж Оруэлл', duration=11.5)

    # Проверка свойств (только для чтения)
    # paper_book.name = "Новое название"  # Ошибка! AttributeError

    # Проверка валидации
    try:
        paper_book.pages = -100  # Ошибка! ValueError
    except ValueError as e:
        print(f"Ошибка: {e}")

    try:
        audio_book.duration = "10"  # Ошибка! TypeError
    except TypeError as e:
        print(f"Ошибка: {e}")
