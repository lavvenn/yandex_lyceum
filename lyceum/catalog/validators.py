from string import punctuation

from django.core import validators


def luxurious_excellent_validator(value):
    must_be_word = ['роскошно', 'превосходно']
    cleen_value = value.lower().translate(value.maketrans('', '', punctuation))

    all_cleen_value_words = cleen_value.split(' ')

    if not any(element in must_be_word for element in all_cleen_value_words):
        raise validators.ValidationError(
            'Обязательно содержится слово превосходно или роскошно'
        )
    return value
