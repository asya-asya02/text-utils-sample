"""
Модуль для анализа текста: подсчёт слов, символов, частоты слов.
"""

def count_words(text: str) -> int:
    """Возвращает количество слов в тексте."""
    words = text.split()
    return len(words)

def count_characters(text: str, count_spaces: bool = False) -> int:
    """
    Возвращает количество символов в тексте.
    Если count_spaces = False, пробелы не учитываются.
    """
    if count_spaces:
        return len(text)
    return len(text.replace(" ", ""))

def word_frequency(text: str) -> dict:
    """
    Возвращает словарь с частотой каждого слова.
    Знаки препинания удаляются, регистр игнорируется.
    """
    import string
    translator = str.maketrans('', '', string.punctuation)
    cleaned = text.translate(translator).lower()
    words = cleaned.split()
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq
