# text-utils-sample

Простой пакет для работы с текстом на Python. Предоставляет функции для анализа, форматирования и проверки текста.

## Установка

Установите пакет с помощью pip:

```bash
pip install text-utils-sample

Использование

Примеры работы с функциями пакета:

python
from text_utils import count_words, capitalize_words, is_palindrome

text = "hello world"
print(count_words(text)) # 2
print(capitalize_words(text)) # Hello World
print(is_palindrome("A man a plan a canal Panama"))  # True

Доступные функции:

Модуль analysis
count_words(text) – возвращает количество слов в строке.
count_characters(text, count_spaces=False) – количество символов (с пробелами или без).
word_frequency(text) – частотный словарь слов.

Модуль formatting
capitalize_words(text) – капитализирует каждое слово.
remove_extra_spaces(text) – удаляет лишние пробелы.
reverse_string(text) – переворачивает строку.
strip_punctuation(text) – удаляет знаки препинания.

Модуль validation
is_palindrome(text) – проверяет, является ли строка палиндромом.
is_digit_string(text) – состоит ли строка только из цифр.
is_alpha_string(text) – состоит ли строка только из букв.

Требования
Python 3.6 или выше.

Лицензия
Этот проект распространяется под лицензией MIT. Подробнее см. файл LICENSE.

