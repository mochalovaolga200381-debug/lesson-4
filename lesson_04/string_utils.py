class StringUtils:
    """
    Класс с полезными утилитами для обработки строк
    """

    def capitalize(self, string: str) -> str:
        """
        Принимает на вход текст, делает первую букву заглавной
        и возвращает этот же текст.
        Пример: `capitalize("skypro") -> "Skypro"`
        """
        return string.capitalize()

    def trim(self, string: str) -> str:
        """
        Принимает на вход текст и удаляет пробелы в начале.
        Пример: `trim("   skypro") -> "skypro"`
        """
        whitespace = " "
        while string.startswith(whitespace):
            string = string.removeprefix(whitespace)
        return string

    def contains(self, string: str, symbol: str) -> bool:
        """
        Возвращает `True`, если строка содержит искомый символ,
        и `False` — если нет.
        """
        res = False
        try:
            res = string.index(symbol) > -1
        except ValueError:
            pass
        return res

    def delete_symbol(self, string: str, symbol: str) -> str:
        """
        Удаляет все подстроки из переданной строки.
        """
        if string.find(symbol) != -1:
            string = string.replace(symbol, "")
        return string
    