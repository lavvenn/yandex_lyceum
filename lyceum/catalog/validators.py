import re

from django.core.exceptions import ValidationError


def luxurious_excellent_validator(value):
    must_be_words = ['роскошно', 'превосходно']
    text = value.lower()
    # Удаляем все символы, кроме букв и пробелов (цифры тоже убираются)
    text = re.sub(r'[^а-яё\s]', ' ', text)
    words = text.split()
    if not any(word in must_be_words for word in words):
        raise ValidationError(
            'Обязательно содержится слово превосходно или роскошно',
        )
    return str(value)
