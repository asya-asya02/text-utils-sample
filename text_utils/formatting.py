"""
Модуль для форматирования текста: капитализация, удаление лишних пробелов, обратный порядок.
"""

def capitalize_words(text: str) -> str:
    """Капитализирует каждое слово в строке."""
    return ' '.join(word.capitalize() for word in text.split())

def remove_extra_spaces(text: str) -> str:
    """Удаляет лишние пробелы (двойные, в начале и конце)."""
    return ' '.join(text.split())

def reverse_string(text: str) -> str:
    """Возвращает строку задом наперед."""
    return text[::-1]

def strip_punctuation(text: str) -> str:
    """Удаляет все знаки препинания из строки."""
    import string
    return text.translate(str.maketrans('', '', string.punctuation))
