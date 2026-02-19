"""
text_utils – пакет для работы с текстом.
"""

from .analysis import count_words, count_characters, word_frequency
from .formatting import capitalize_words, remove_extra_spaces, reverse_string, strip_punctuation
from .validation import is_palindrome, is_digit_string, is_alpha_string

__all__ = [
    'count_words',
    'count_characters',
    'word_frequency',
    'capitalize_words',
    'remove_extra_spaces',
    'reverse_string',
    'strip_punctuation',
    'is_palindrome',
    'is_digit_string',
    'is_alpha_string',
]

__version__ = '0.1.0'
