import re

from django.core.exceptions import ValidationError


def luxurious_excellent_validator(value):
    must_be_words = ['роскошно', 'превосходно']
    text = value.lower()
    text = re.sub(
        r'[^а-яё\s]',
        ' ',
        text,
    )  # удалить всё, кроме русских букв и пробелов
    words = text.split()
    if not words:
        print('Текст не содержит слов')
        raise ValidationError('Текст не содержит слов')
    if not any(word in must_be_words for word in words):
        print(f'{value}--')
        raise ValidationError(
            'Обязательно содержится слово превосходно или роскошно',
        )
    print(f'{value}++')
    return str(value)
