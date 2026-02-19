"""
Модуль для проверки текста: палиндром, только цифры, только буквы и т.д.
"""

def is_palindrome(text: str) -> bool:
    """
    Проверяет, является ли строка палиндромом.
    Игнорирует пробелы, знаки препинания и регистр.
    """
    import string
    cleaned = ''.join(ch.lower() for ch in text if ch not in string.whitespace + string.punctuation)
    return cleaned == cleaned[::-1]

def is_digit_string(text: str) -> bool:
    """Проверяет, состоит ли строка только из цифр."""
    return text.isdigit()

def is_alpha_string(text: str) -> bool:
    """Проверяет, состоит ли строка только из букв."""
    return text.isalpha()
