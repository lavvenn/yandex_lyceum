from string import punctuation

from django.core import validators


def luxurious_excellent_validator(value):
    must_be_word = ['роскошно', 'превосходно']
    cleen_value = value.lower().translate(str.maketrans('', '', punctuation))
    for word in must_be_word:
        if word in cleen_value:
            return value
    raise validators.ValidationError(
        'Обязательно содержится слово превосходно или роскошно',
    )
