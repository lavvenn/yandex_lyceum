import re

from django.core.exceptions import ValidationError


def luxurious_excellent_validator(value):
    must_be_words = ['роскошно', 'превосходно']
    text = value.lower()
    text = re.sub(
        r'[^a-zA-Zа-яА-ЯёЁ\s]',
        ' ',
        text,
    )  # удалить всё, кроме русских букв и пробелов
    words = text.split()
    if not words:
        raise ValidationError('Текст не содержит слов')
    if not any(word in must_be_words for word in words):
        raise ValidationError(
            'Обязательно содержится слово превосходно или роскошно',
        )
    return str(value)
