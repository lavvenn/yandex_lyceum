from string import punctuation

from django.core import validators


def luxurious_excellent_validator(value):
    must_be_words = ['роскошно', 'превосходно']

    low_text = value.lower()

    for p in punctuation:
        low_text = low_text.replace(p, ' ')

    words = low_text.split()

    for word in must_be_words:
        if word in words:
            return value

    raise validators.ValidationError(
        'Обязательно содержится слово превосходно или роскошно',
    )
